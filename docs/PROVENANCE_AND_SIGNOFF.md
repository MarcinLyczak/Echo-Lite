# Provenance, protocols, and sign-off (practical)

This repo may contain contributions drafted with help from multiple LLM sessions (“instances”) and then integrated by the maintainer.

## What we can (and cannot) prove from the repo alone

- **Can prove:** the *current* file set and its integrity (PUBLIC_PACK ledger + fingerprint; optional ciphertext commitments).
- **Cannot prove (by default):** which specific LLM instance drafted which paragraph, or how many instances participated.

If you want that level of accountability, you need an explicit **sign‑off log**.

## Protocol layers used in this project

Echo‑Lite uses several *named layers* (see `docs/LEVELS_7.md`):

- **KLAM (L2)** — message‑level integrity chain for conversation records (hash‑chained `Ht.jsonl`).
  - Tools: `tools/tools/echo_msg_hash.py`, `tools/tools/echo_ht_validate.py`
  - Docs: `tools/docs/HASHING_METHOD.md`, `tools/docs/AUTOLOG_IN_CHAT.md`

- **ECHO_CHANNEL / CANON→INDEX→LEDGER (L3)** — artefact ledger for files/attachments (SHA‑256 list + fingerprint).
  - Tools: `tools/tools/echo_ledger.py`, `tools/tools/echo_sync.py`
  - Docs: `tools/docs/ECHO_SYNC.md`, `docs/ARTIFACT_INDEX.md`

- **Anchors (L4)** — public commitments to private evidence via ciphertext hashes.
  - Files: `anchors/ANCHOR_PUBLIC.json`, `public_kit/PUBLIC_PACK/anchors/*`
  - Docs: `docs/AUTHORSHIP_EVIDENCE.md`, `docs/TRANSCRIPTS_POLICY.md`

## Recommended sign‑off mechanism (to answer “who approved what?”)

Start from `anchors/RELEASE_SIGNOFFS.template.jsonl` (copy it to `anchors/RELEASE_SIGNOFFS.jsonl`, append‑only) and require that each reviewer (human or LLM session operator) records:

- release fingerprint (`public_kit/PUBLIC_PACK/FINGERPRINT.txt`)
- hash of the distributed ZIP/tarball
- `instance_id` / `model_id` (if applicable)
- timestamp
- optional signature (PGP/QES) over the above

Example line (JSONL):

```json
{"ts":"2026-02-23T19:00:00Z","fingerprint":"…","zip_sha256":"…","instance_id":"Echo2","model_id":"gpt-…","scope":"review+tests","sig":"OPTIONAL"}
```

Without this, the honest answer to “how many instances participated?” is: **unknown / not recorded**.

