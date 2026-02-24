# Merge notes — 2026-02-21

This repo view is a *doc-complete* freeze built on top of the canonical **transcripts-commitment** base.

## What was merged

Base:
- `ECHO_LITE_v0.2.3_with_transcripts_commitment_PUBLIC_ONLY` (keeps `PUBLIC_PACK` ledger+fingerprint and the transcripts commitment anchor).

Added back (documentation completeness):
- `docs/ARTIFACT_INDEX(.pl).md`
- `docs/CASE_STUDIES/`
- `docs/TRANSCRIPTS_POLICY(.pl).md`
- the corresponding cross-links in `README*`, `docs/START_HERE*`, `docs/TIMELINE*`, `docs/FAQ.md`.

Added (paper artefact):
- `papers/ARCH_LEVELS/main.tex` (ARCH-LEVELS / Minds & Machines adaptation).

Updated (clarity):
- expanded `tools/docs/HASHING_METHOD.md` canonicalization rules to match `tools/tools/echo_msg_hash.py`.

## Integrity note

`public_kit/PUBLIC_PACK/` was **not** modified here; its `LEDGER__sha256.txt` and `FINGERPRINT.txt` remain the canonical public commitment.
