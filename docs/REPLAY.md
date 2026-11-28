# Replay the saved export

The proof export is optional and belongs in a GitHub Release, not Git history. Use the release tagged `reproduction-2026-11-27` in [this repository](https://github.com/crackergus/VPvsVNP/releases/tag/reproduction-2026-11-27), after it has been uploaded by the publisher.

Obtain `vp-vnp-solution.ndjson.gz`, then decompress it locally as `solution.ndjson`. Verify the decompressed file before running a checker:

```sh
python3 scripts/verify_evidence.py --export /absolute/path/to/solution.ndjson
```

Expected size: **620,809,074 bytes**. Expected SHA-256:

```text
f91fad1529c43b69b7e87e1c1d79093b0ec0595d561a615fcdbbca47e652cd3b
```

Build Nanoda from `https://github.com/robsimmons/nanoda_lib` at commit `68d5ca9db226849b41a6fff59d796ff19d0a8840`, inspect its build configuration and use its original Cargo lockfile:

```sh
cargo build --release --locked
```

This requires a working Rust toolchain and native linker. Do not execute downloaded build code with elevated privileges. The recorded run used Rust 1.100.1; platform details and linker bootstrap differences are documented in [METHOD.md](METHOD.md).

Place a copy of `replay/config.json` next to `solution.ndjson` and, from that directory, invoke the built `nanoda_bin` with the configuration path. The configuration permits only the three recorded standard axioms and makes unpermitted exported axioms a hard error. The checker may be silent on success; preserve the actual exit code. A nonzero exit is not acceptance.

This standalone replay checks the saved formal terms with Nanoda. It does not rebuild upstream source, run Comparator's statement matching or establish semantic agreement with the paper. Use the full source workflow for those recorded checks.

The tiny positive and negative examples are in `controls`. Run each from that directory using its JSON configuration. Positive exit 0 and negative exit 1 with a `sorryAx` refusal are the recorded outcomes. Pretty-printer diagnostics are preserved separately from type-checking outcomes.
