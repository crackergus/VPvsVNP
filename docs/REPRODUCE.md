# Rebuild from upstream sources

The steps below describe the recorded verification path. They are documentation, not an installer. Provision the dependencies in a disposable, non-root Linux environment and inspect upstream build files before executing them. This preparation did not rerun the proof.

## Prerequisites

Use Git, Python, Bash, jq, Go, Cargo/Rust and Elan, with both `leanprover/lean4:v4.33.1` and `leanprover/lean4:v4.34.0-rc1` available. The recorded tool versions are in [environment.json](../evidence/environment.json). Use dedicated local toolchain/cache directories if global configuration must remain unchanged. Do not run the proof build or checker as root.

Start in a new working directory:

```sh
git -c core.hooksPath=/dev/null clone --no-checkout https://github.com/anthropics/formal-math.git formal-math
git -C formal-math -c core.hooksPath=/dev/null checkout --detach 11b6c7e3c927df2658f513b6b68ea7f8929c62c5
git -C formal-math rev-parse HEAD
git -C formal-math status --porcelain
```

Check the commit against the pin above and the source SHA-256 inventory in this repository. Inspect `vp-vnp/lakefile.toml`, `vp-vnp/lake-manifest.json`, the dependency build configurations, `.github/scripts/comparator-check.sh` and the checker revisions listed in [METHOD.md](METHOD.md).

From `formal-math/vp-vnp`, record each command's full output and exit status:

```sh
lean --version
lake --version
lake exe cache get
lake build
lake env lean scripts/PrintAxioms.lean
```

The final command must name the five recorded theorems. The only permitted axioms are `propext`, `Classical.choice` and `Quot.sound`. The intentionally incomplete Challenge is separate from the proved Solution. A successful build alone is not an axiom audit or a kernel replay.

## Upstream Comparator

Choose dedicated absolute directories for the tool checkouts and logs. Fix the checker revisions explicitly rather than following moving branches:

```sh
export TOOLS_DIR="$(cd ../.. && pwd)/verification-tools"
export LOG_DIR="$(cd ../.. && pwd)/verification-logs"
export COMPARATOR_COMMIT=575674928e239f5bc452aab72d1dd7b0f1326494
export LEAN4EXPORT_COMMIT=15f6055e299ad5b89345e533cc2192f4cc00f659
export NANODA_COMMIT=68d5ca9db226849b41a6fff59d796ff19d0a8840
export LANDRUN_COMMIT=811cfff51ceaf3d9843708aa6d22e9b84ccac8b4
```

The published script is:

```sh
bash ../.github/scripts/comparator-check.sh
```

Apply the additional Unix-socket restriction described in the [pinned Comparator documentation](https://github.com/leanprover/comparator/blob/575674928e239f5bc452aab72d1dd7b0f1326494/README.md). This run used a systemd transient service configured with the ordinary user's UID/GID and `RestrictAddressFamilies=~AF_UNIX`, passing the required local tool/cache environment. The service manager had guest-administration privileges; the actual command ran as the ordinary user. A working user-service equivalent is another documented route. Check that the restriction is actually enforced and that Landrun executes successfully on the selected kernel; do not replace it with a no-op shim and label that the upstream isolation check.

Success requires exit 0, both kernel acceptance messages and `Your solution is okay!`. Preserve the exact configuration with Nanoda enabled, the axiom audit and all logs. Recheck source hashes and commits afterwards. A new machine may produce different compiled binary hashes; report its own environment and results.
