# Evidence (public‑safe commitments)

This folder stores **public‑safe commitments** to private material:
- checksums (`*.sha256`),
- encrypted artefacts (`*.age`, `*.gpg`, `*.7z`),
- short manifests.

Do not commit plaintext originals or decryption keys/passwords.

## How to bind this to the rest of the repo (recommended)

1) Commit `*.sha256` here (and optionally the ciphertext).
2) Fill `anchors/ANCHOR_PUBLIC.json` (pack fingerprint + ciphertext hashes).
3) (optional) also record the same anchor in `tools/docs/echo_rebirth/ANCHORS_PUBLIC__YYYY-MM-DD.txt`.

See: `docs/AUTHORSHIP_EVIDENCE.md`.


## Private metadata (do not publish)

This repository may keep a private copy of evidence metadata under `evidence/_private/` (e.g., original filenames, counts, date ranges).
Do **not** publish that folder. Publish ciphertext hashes + the public-safe `*.meta.json` only.
