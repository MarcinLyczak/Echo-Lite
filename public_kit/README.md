# Echo-Lite Public Kit v0.2.4

This kit is split into two parts:

- `PUBLIC_PACK/` – safe-to-publish templates + governance + ledger + fingerprint.
- `PRIVATE_VAULT_TEMPLATE/` – a suggested private vault layout template (**DO NOT publish**).

Typical workflow:
1) Publish `PUBLIC_PACK/` (or its contents) to GitHub.
2) Keep your real documents in a separate private vault (encrypted at rest).
3) Publish only hashes (anchors) and ciphertext hashes — never plaintext sensitive files.

> Note: `PUBLIC_PACK/FINGERPRINT.txt` is defined as `sha256(PUBLIC_PACK/LEDGER__sha256.txt)`.
