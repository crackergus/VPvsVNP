#!/usr/bin/env python3
"""Refresh the file-consistency manifest after deliberate local publication edits."""
import hashlib
import pathlib

root = pathlib.Path(__file__).resolve().parents[1]
entries = []
for path in sorted(root.rglob('*')):
    if not path.is_file() or '.git' in path.parts or '__pycache__' in path.parts or path.name == 'SHA256SUMS':
        continue
    if not path.resolve().is_relative_to(root):
        raise SystemExit('Refusing a symlink outside the publication folder')
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(4 * 1024 * 1024), b''):
            digest.update(chunk)
    entries.append(digest.hexdigest() + '  ' + path.relative_to(root).as_posix() + '\n')
(root / 'SHA256SUMS').write_text(''.join(entries), encoding='utf-8')
print('Updated checksums for', len(entries), 'files. No mathematical verification was run.')
