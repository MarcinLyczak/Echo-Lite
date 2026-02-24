# PRIVATE VAULT (template)

**Do not publish this directory. Encrypt at rest.**

This folder is a local-only layout suggestion for your private materials:
PDFs, scans, NDAs, exports, raw transcripts, IDs — anything that must not end up in a public git repository.

## Rules

1) Keep this directory **outside** the Echo-Lite repo.
2) If you must keep it near the repo, keep it in a sibling folder (not nested).
3) Treat hashes as potentially sensitive (membership leakage). If needed, hash ciphertext.

## Minimal workflow

- Put originals under `10_EVIDENCE/`.
- Maintain an index under `20_INDEX/`.
- Generate a SHA-256 ledger under `30_LEDGER/`.
- Keep your interaction logs under `40_LOGS/` (e.g., `Ht.jsonl`). Start from `examples/Ht_TEMPLATE__*.jsonl`.
- Publish only redacted excerpts and/or anchors in the public repo.

See also: `VAULT_LAYOUT.md`.
