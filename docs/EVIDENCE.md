# Evidence provenance and publication changes

The public evidence is an allowlisted, redacted derivative of the local run. Original local logs and the complete troubleshooting archive are retained privately and are not included in this publication package.

`evidence/log-index.json` records the SHA-256 of each original local log and of its published derivative. Redactions replace host/user paths with `${AUDIT_ROOT}`, `${HOST_HOME}`, `${LINUX_WORK}`, `${GUEST_HOME}` and `${VM_RUNTIME}`. Transient service and temporary-file identifiers are generalized. Timestamps, checker revisions, theorem names, axiom lists, warning text, acceptance messages and exit codes are preserved. Redacted commands are historical records, not portable command scripts.

The interrupted Linux build log has return code -15 (SIGTERM); this records an intentional concurrency change. The negative control has exit 1 by design. Neither is counted as a failed final proof check or concealed by a zero exit wrapper. The final build, axiom audit, Comparator and native Nanoda logs each record exit 0.

`SHA256SUMS` covers all files in the small repository, except itself. It authenticates file consistency relative to the manifest, not authorship or an independently witnessed run. No cryptographic signing or third-party attestation is claimed. The local verification helper only validates this evidence package; it does not rerun mathematical verification. After deliberate publication edits, regenerate the manifest with `python3 scripts/update_checksums.py`, then run `python3 scripts/verify_evidence.py` again. Refreshing checksums does not authenticate a run or revalidate the mathematics.

The proof export is byte-identical to the captured Nanoda input and is not text-redacted. Automated screening found no local usernames, personal home paths or configured authentication-token patterns. This screening is not a universal secret detector. The compressed release asset has its own checksum; the uncompressed hash is the invariant used by both recorded replays.

No private SSH configuration, SSH keys, VM disks, user email, complete host inventory, local command history or original private archive is included. Technical OS/architecture and VM resource details needed to interpret the run are retained. The publication does not reproduce the upstream paper/source tree; immutable links and source hash inventories identify them. Upstream license/notice texts are preserved for the derived exported material.
