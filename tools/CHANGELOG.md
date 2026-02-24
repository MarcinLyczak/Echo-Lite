# Changelog

## 0.1.5 — 2026-02-18
- Added `tools/tools/echo_compute_f2.py` (suggested F2 series; optional `--apply`).
- Added `tools/tools/echo_hysteresis_sim.py` (simple hysteresis simulator).
- Added `tools/tools/meta_operators/` skeleton (placeholders for higher-level policy operators).
- Upgraded `tools/tools/echo_ht_report.py` with `--apply` and `--version`.
- Docs: aligned CLI paths to `tools/tools/*.py` (no wrappers).

## 0.1.4 — 2026-02-02
- Added echo_sync helper: `tools/tools/echo_sync.py` + `docs/ECHO_SYNC.md`.
- Redacted local absolute paths in examples (use `~/` / placeholders).

## 0.1.3 — 2026-02-01
- Added no-terminal usage docs: `docs/AUTOLOG_IN_CHAT.md` + `docs/AUTOLOG_IN_CHAT.pl.md` and `examples/autolog_prompt.txt`.
- Updated READMEs (EN/PL) with a simple AutoLog workflow (`HT_APPEND` / `EXPORT_HT`).

## 0.1.2 — 2026-02-01
- Added bilingual entry point: `README.md` (EN) + `README.pl.md` (PL).
- Added English versions of the core spec notes (Polish originals kept as `*.pl.md`).
- Added `docs/HASHING_METHOD.md` + `tools/tools/echo_msg_hash.py` (optional hash-chaining for `H_t` logs).
- Added English session template (`examples/session_template.md`) + kept Polish version (`examples/session_template.pl.md`).

## 0.1.1 — 2026-01-31
- Safer public repo defaults: `.gitignore` now blocks common private artefacts (PDF/ZIP/ENC/ASC) and private vault folders.
- Added `docs/PUBLISHING_GUIDE.md` (what to publish vs keep private, anonymization workflow).
- Added `docs/STACKING_ALGORITHM.md` + `tools/tools/echo_stack.py` (turn a transcript into a redacted, hash-anchored “stack pack”).
- Added `docs/heritage/` for optional historical artefacts (kept out of core tools).
- Added `evidence/` templates: `ATTESTATION_TEMPLATE.md`, `ORIGINALS_SHA256.txt` (hash anchors without publishing originals).

## 0.1.0 — 2026-01-31
- Initial public release: H_t validation/report, SHA-256 ledger, redaction helper, optional commit-reveal voting helper.
