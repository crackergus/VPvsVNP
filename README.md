# Independent reproduction of the Anthropic VP VNP formal checks

This repository records a separate local execution of Anthropic's published Lean verification for **VP ≠ VNP**, at commit [`11b6c7e3c927df2658f513b6b68ea7f8929c62c5`](https://github.com/anthropics/formal-math/tree/11b6c7e3c927df2658f513b6b68ea7f8929c62c5/vp-vnp).

**The recorded formal checks passed.** The run took place on 27 November 2026 on an Apple Silicon Mac, using a local Linux ARM64 VM for the upstream workflow. Nanoda also accepted the same exported terms when run natively on macOS ARM64.

| Check | Recorded result | Evidence |
| --- | --- | --- |
| Official `lake build` | Exit 0, 9,032 Lake jobs including cached dependencies | [Build log](evidence/logs/linux-official-build-two-workers.log) |
| Five final theorems | Only `propext`, `Classical.choice`, `Quot.sound` | [Axiom log](evidence/logs/linux-final-axioms.log) |
| Comparator statement matching | Accepted | [Full Comparator log](evidence/logs/linux-official-comparator.log) |
| Nanoda independent kernel | Accepted | Same Comparator log |
| Lean kernel replay through Comparator | Accepted | Same Comparator log |
| Native macOS ARM64 Nanoda | Exit 0 on the identical export | [Native log](evidence/logs/native-macos-nanoda.log) |
| Final source integrity | Pinned commits, clean tracked worktrees, 9,844 dependency files checked | [Postflight](evidence/source-postflight.json) |

The five targets are `Solution.mainTheorem`, `Solution.mainTheoremApprox`, `Solution.separation`, `Solution.separationClosure` and `Solution.permanent_over_real`. The upstream Challenge placeholders are expected; no `sorry` warning outside Challenge was found in the recorded project builds.

## Scope

“Independent reproduction” means a separate execution of the publisher's artifacts. The theorem statements and formalization are Anthropic's. Nanoda is a separately implemented kernel; running it on two operating systems does **not** create a third independent kernel.

This is an execution report, not a completed mathematical peer review or an independent restatement of the problem. The semantic inspection was preliminary and AI-assisted. It did not establish a new formal bridge to textbook definitions or validate every informal step of the paper. The OpenAI comparison was textual; its formalization was not built in this run. See [scope and semantic notes](docs/SCOPE.md).

The work was performed with OpenAI Codex at the repository publisher's direction. This repository is not an official Anthropic or OpenAI release, and makes no endorsement claim.

## Reproduce or inspect

* [Recorded method and environment](docs/METHOD.md)
* [Rebuild from the pinned upstream sources](docs/REPRODUCE.md)
* [Replay the saved export with Nanoda](docs/REPLAY.md)
* [Pins and source hashes](evidence/inventory.json)
* [Machine-readable results](evidence/results.json)
* [Redaction and evidence provenance](docs/EVIDENCE.md)

Check the small evidence package locally with Python 3.10 or newer:

```sh
python3 scripts/verify_evidence.py
```

That command checks files, recorded results and log markers. It does not rerun Lean or Nanoda. No repository CI run or new proof execution is implied by an evidence check.

## Optional proof export

The exact Nanoda input contains **620,809,074 bytes**, with SHA-256:

```text
f91fad1529c43b69b7e87e1c1d79093b0ec0595d561a615fcdbbca47e652cd3b
```

It is distributed as a compressed asset in this repository's [reproduction release](https://github.com/crackergus/VPvsVNP/releases/tag/reproduction-2026-11-27), outside Git history. The small repository can be inspected without this asset. The [replay instructions](docs/REPLAY.md) explain verification and use.

## Attribution

The mathematical work and formal proof belong to their upstream authors. Original upstream license and notice texts relevant to the exported material are retained in [LICENSES](LICENSES). No new license for the publisher's original report or helper scripts has been selected in this preparation; publication must not be presented as relicensing the upstream work.
