# Recorded verification method

The verification used Anthropic's publication merge `11b6c7e3c927df2658f513b6b68ea7f8929c62c5`, introducing source commit `918c8e2778aee18b0283dc5a33ed39ab3cd63a96`. The `vp-vnp` Git tree was `b076b4b081298c4e909bac3f87f0e4462d1fb2cb`.

The Lean project contains 324 Lean files and 72,932 lines by the recorded count. Lean was `4.33.1`, commit `819816b2e0a3bf405af45ae5c7af2491d8f5bee6`. Mathlib was pinned to `0df444a360eaa60ab8c11dca51a86af692955474`; all nine package revisions are in the source inventory.

## Execution

The upstream build instructions, Lake configurations, manifest, dependency build hooks and verification script were inspected before execution. A native macOS build was interrupted for performance/resource reasons. Its partial artifacts were not used to seed the Linux proof build.

The Linux project started without prebuilt Anthropic proof artifacts. It used Mathlib's official compiled cache. A serial Linux build was interrupted to change concurrency; the successful continuation reused artifacts from that same local Linux execution. The successful final segment used two workers and took **2,793.888 seconds**. This is the duration of that segment, not the entire end-to-end session. The interrupted Linux segment is retained as a separate log with return code -15 (SIGTERM).

The command sequence was `lake exe cache get`, `lake build`, `lake env lean scripts/PrintAxioms.lean`, then the upstream `comparator-check.sh`. Comparator's complete script run took **372.286 seconds** and exited 0. Native macOS Nanoda on the saved export took **84.329 seconds**, exiting 0.

The axiom-printing command printed all five targets with exactly the three standard axioms. The Solution import closure did not contain Challenge in a static import graph inspection. The Comparator log records statement matching, the axiom policy and acceptance by Nanoda and Lean's replay kernel.

## Checker versions

| Component | Revision |
| --- | --- |
| Comparator | `575674928e239f5bc452aab72d1dd7b0f1326494` |
| lean4export | `15f6055e299ad5b89345e533cc2192f4cc00f659` |
| Nanoda | `68d5ca9db226849b41a6fff59d796ff19d0a8840` |
| Landrun | `811cfff51ceaf3d9843708aa6d22e9b84ccac8b4` |

Comparator used its own pinned Lean `4.34.0-rc1`. The exporter revision came from the `v4.33.0` tag and was built with `4.33.1`, following the patch fallback in the upstream script. Rust was 1.100.1, Go 1.27.4, Elan 4.2.3 and jq 1.8.2. Nanoda used the original Cargo lockfile. Its Linux link step used the Clang driver distributed with Lean and a local link to the already installed `libutil.so.1`; its checking logic remained the Rust implementation at the pinned commit.

## Isolation and controls

The local VM ran Ubuntu 24.04.4 LTS, kernel 6.8.0-117-generic, aarch64, with four vCPUs, 8 GiB RAM and 4 GiB swap. Proof and checker processes ran as a non-root user. The upstream Landrun invocation used `--best-effort`: this kernel provides Landlock ABI 4, not the full ABI requested by that Landrun version. A systemd `RestrictAddressFamilies=~AF_UNIX` wrapper supplied the additional Unix socket restriction described by Comparator. The preflight log records the blocked socket operation and non-root execution. VM provisioning and the system service manager require administration inside the guest; the proof/checker executables did not run as root.

The native Nanoda run used a macOS sandbox with networking denied. Its input hash matches the Linux export. The VM was stopped after verification; native replay did not require restarting it.

Nanoda accepted a four-declaration positive control and rejected a `False` proof using `sorryAx`. The negative control's exit 1 is expected. The positive control also reported a pretty-printer diagnostic, `Unable to print axioms`, with no type-checker errors. This diagnostic is preserved in its log.

## Recorded deviations

A transfer filter initially omitted Git metadata and seven nonmathematical benchmark files, producing a Mathlib dirty-worktree warning. The files were restored; comparison of all 9,844 dependency source files found no mismatches. Final postflight checks found clean tracked worktrees at every checker pin and the expected hashes for the upstream project.

The native macOS Comparator bootstrap encountered an allocator failure in its Lean release candidate. A diagnostic attempt with Lean 4.33.1 lacked the required replay API. Neither attempt is counted as acceptance. The successful Comparator run used the unchanged Linux workflow and its requested toolchain.

The original concurrent command index suffered an append collision. This public package uses the per-command logs and a separately generated log index; it does not publish or silently repair the damaged private index. The complete local troubleshooting archive is retained privately.
