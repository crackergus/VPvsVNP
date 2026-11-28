#!/usr/bin/env python3
"""Check the published evidence, without network access or running a proof checker."""
import argparse
import hashlib
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
PIN = '11b6c7e3c927df2658f513b6b68ea7f8929c62c5'
EXPORT_HASH = 'f91fad1529c43b69b7e87e1c1d79093b0ec0595d561a615fcdbbca47e652cd3b'
TARGETS = {'mainTheorem', 'mainTheoremApprox', 'separation', 'separationClosure', 'permanent_over_real'}
AXIOMS = {'propext', 'Classical.choice', 'Quot.sound'}

def require(value, message):
    if not value:
        raise ValueError(message)

def sha(path):
    h = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(4 * 1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()

def load(name):
    return json.loads((ROOT / name).read_text(encoding='utf-8'))

def path_inside(name):
    p = pathlib.PurePosixPath(name)
    require(not p.is_absolute() and '..' not in p.parts, 'Unsafe manifest path')
    result = (ROOT / name).resolve()
    require(result.is_relative_to(ROOT), 'Manifest path escapes the repository')
    return result

def checksums():
    entries = {}
    for line in (ROOT / 'SHA256SUMS').read_text().splitlines():
        expected, name = line.split('  ', 1)
        require(bool(re.fullmatch(r'[0-9a-f]{64}', expected)), 'Invalid checksum')
        require(name not in entries, 'Duplicate checksum path')
        entries[name] = expected
        require(sha(path_inside(name)) == expected, 'Checksum mismatch: ' + name)
    expected_files = {str(p.relative_to(ROOT)) for p in ROOT.rglob('*')
                      if p.is_file() and '.git' not in p.parts and '__pycache__' not in p.parts
                      and p.name != 'SHA256SUMS'}
    require(set(entries) == expected_files, 'Manifest does not cover exactly the public files')
    return len(entries)

def exit_code(name):
    text = (ROOT / 'evidence/logs' / (name + '.log')).read_text()
    codes = re.findall(r'^EXIT_CODE (-?\d+)$', text, re.M)
    require(len(codes) == 1, 'Missing or ambiguous exit code: ' + name)
    return int(codes[0]), text

def check():
    count = checksums()
    inventory = load('evidence/inventory.json')
    require(inventory['commit'] == PIN, 'Unexpected upstream pin')
    result = load('evidence/results.json')
    require(set(result['axioms']) == TARGETS, 'Unexpected theorem set')
    require(all(set(v) == AXIOMS for v in result['axioms'].values()), 'Unexpected axiom list')
    for field in ['formal_checks_pass', 'build_pass', 'axiom_audit_pass',
                  'comparator_pass', 'source_postflight_pass', 'native_macos_nanoda_pass']:
        require(result.get(field) is True, 'Recorded result is not a pass: ' + field)
    require(result['unexpected_sorry_warnings'] == [], 'Unexpected recorded sorry warning')
    for name in ['linux-official-build-two-workers', 'linux-final-axioms',
                 'linux-official-comparator', 'linux-postflight-check',
                 'linux-full-source-check', 'native-macos-nanoda']:
        code, _ = exit_code(name)
        require(code == 0, 'Recorded command did not succeed: ' + name)
    _, axioms_text = exit_code('linux-final-axioms')
    parsed = {}
    for name, values in re.findall(r"'Solution\.([^']+)' depends on axioms:\s*\[([^]]*)\]", axioms_text):
        parsed[name] = {x.strip() for x in values.split(',')}
    require(set(parsed) == TARGETS and all(v == AXIOMS for v in parsed.values()), 'Axiom log disagrees with summary')
    _, comparison = exit_code('linux-official-comparator')
    for marker in ['nanoda kernel accepts the solution', 'Lean default kernel accepts the solution',
                   'Your solution is okay!', 'PASS comparator.json']:
        require(marker in comparison, 'Comparator marker absent: ' + marker)
    for name in ['linux-official-build', 'linux-official-build-two-workers']:
        _, text = exit_code(name)
        for line in text.splitlines():
            if 'declaration uses' in line and 'sorry' in line:
                require(bool(re.search(r'Challenge(?:/[^ :]*)?\.lean:', line)), 'sorry warning outside Challenge')
    require(exit_code('linux-official-build')[0] == -15, 'Interrupted build record changed')
    require(exit_code('linux-nanoda-positive-control')[0] == 0, 'Positive control failed')
    negative, text = exit_code('linux-nanoda-negative-control')
    require(negative == 1 and 'unpermitted axiom "sorryAx"' in text, 'Negative control was not rejected as expected')
    config = load('evidence/comparator.json')
    require(config['enable_nanoda'] is True, 'Nanoda disabled')
    require(set(config['permitted_axioms']) == AXIOMS, 'Comparator axiom policy changed')
    require(set(config['theorem_names']) == {'Solution.' + x for x in TARGETS}, 'Comparator target set changed')
    require(config['definition_names'] == [], 'Unexpected definition holes')
    post = load('evidence/source-postflight.json')
    require(post['dependency_files_checked'] == 9844, 'Dependency count changed')
    require(post['repositories']['formal-math']['commit'] == PIN, 'Postflight pin mismatch')
    require(all(v['git_status'] == '' for v in post['repositories'].values()), 'Dirty final worktree')
    for item in load('evidence/log-index.json'):
        require(sha(ROOT / 'evidence' / item['file']) == item['published_sha256'], 'Published log hash mismatch')
        require(bool(re.fullmatch('[0-9a-f]{64}', item['original_sha256'])), 'Invalid original-log digest')
    require(load('evidence/export.json')['sha256'] == EXPORT_HASH, 'Export pin changed')
    native = load('evidence/native-nanoda.json')
    require(native['input_sha256'] == EXPORT_HASH, 'Native run used a different input')
    print('PASS: checksums and recorded evidence are consistent (' + str(count) + ' files).')
    print('This validates the evidence package; it does not rerun Lean or Nanoda.')

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--export', type=pathlib.Path, help='also check a decompressed solution.ndjson')
    args = parser.parse_args()
    check()
    if args.export:
        require(args.export.stat().st_size == 620809074, 'Unexpected export size')
        require(sha(args.export) == EXPORT_HASH, 'Export SHA-256 mismatch')
        print('PASS: saved export size and SHA-256 match the recorded Nanoda input.')

if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError, KeyError, TypeError, json.JSONDecodeError) as exc:
        print('FAIL: ' + str(exc), file=sys.stderr)
        sys.exit(1)
