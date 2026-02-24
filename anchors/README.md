# Anchors (public commitments)

This folder stores *small, public‑safe* “anchor” files that bind:

- a **public release fingerprint** (from `public_kit/PUBLIC_PACK/FINGERPRINT.txt`), and
- hashes of **encrypted private artefacts** (ciphertexts), stored under `evidence/`.

The main file is:

- `ANCHOR_PUBLIC.json`

Workflow (typical):
1) Generate an encrypted bundle of your private material (`age`/`gpg`/`7z`).
2) Compute SHA‑256 of the ciphertext and store it in `evidence/*.sha256`.
3) Update `ANCHOR_PUBLIC.json` (`ciphertext_hashes`).
4) Commit + (optional) make a signed tag.

See: `docs/AUTHORSHIP_EVIDENCE.md`.
