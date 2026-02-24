# Artifact index

Echo‑Lite is easiest to understand **from artefacts**, not from transcripts. This index maps “what exists” to “who it’s for”.

## If you only have 10 minutes

1) Start: `docs/START_HERE.md`
2) The public protocol pack: `public_kit/PUBLIC_PACK/`
3) How to publish safely: `tools/docs/PUBLISHING_GUIDE.md`
4) Project notes (coupling): `docs/COUPLING_NOTES.md`

## Core artefacts (public)

### Public Pack (portable, self‑verifying)

Path: `public_kit/PUBLIC_PACK/`

- `ECHO_LITE__PUBLIC_PROTOCOL__BILINGUAL.md` — the public protocol (what claims mean, what to verify).
- `LEDGER__sha256.txt` — SHA‑256 list of pack files (integrity manifest).
- `FINGERPRINT.txt` — SHA‑256 of the ledger (one‑line commitment).
- `anchors/` — optional “public commitments” (e.g., hashes of ciphertext that stays private).

### Specs (what the system claims to be)

Path: `tools/spec/`

- `ECHO_LITE_SPEC__v0.1__2026-01-29.md` (+ `.pl.md`)
- `ECHO_TASKLIST__v0.1__2026-01-29.md` (+ `.pl.md`)
- `ECHO_ONEPAGER__internal__2026-01-29.md` (+ `.pl.md`)

### Tooling (how to operate it)

Path: `tools/tools/`

- `echo_ledger.py` — generate/verify ledgers (the integrity layer).
- `redact.py` — create public‑safe excerpts from private material.
- `echo_stack.py` — package excerpts as “stacks” with their own ledgers.
- `echo_ht_validate.py` / `echo_ht_report.py` — validate/report AutoLog JSONL (`H_t`).
- `echo_msg_hash.py` — compute message hashes (hash‑chain support).
- `echo_levels.py` — summarize levels (`L_t`) over time.
- `echo_recall.py` — quick “what happened recently” helper on `Ht.jsonl`.

### Docs (how to use it)

- AutoLog in chat: `tools/docs/AUTOLOG_IN_CHAT.md` (+ `.pl.md`)
- Levels reference: `tools/docs/AUDIT_LEVELS.md` (+ `.pl.md`)
- Hashing method: `tools/docs/HASHING_METHOD.md`
- Public‑safe publishing: `tools/docs/PUBLISHING_GUIDE.md`
- CANON → INDEX → LEDGER (explainer): `docs/CANON_INDEX_LEDGER.md` (+ `.pl.md`)

## Case studies (recommended way to tell the story)

Path: `docs/CASE_STUDIES/`

- Use the template to document *work → artefacts → results*.
- Keep raw transcripts private; quote only curated excerpts with context.

## Transcripts policy

- Default: transcripts stay private (`VAULT`), not in this repo.
- See: `docs/TRANSCRIPTS_POLICY.md`

## Paper artefact (ARCH-LEVELS)

Path: `papers/ARCH_LEVELS/`

- `main.tex` — ARCH‑LEVELS / *Minds & Machines* adaptation used as theory background for `docs/ARCH_LEVELS_MAPPING.md`.
