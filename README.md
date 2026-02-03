# Echo‑Lite (Public Kit + Tools)

## What this is (in one paragraph)

Echo‑Lite provides an operational, public‑safe, tamper‑evident workflow for human–AI work when context can be lost (session resets, fragmented threads, tool changes). Instead of relying on “memory”, it anchors collaboration to artefacts: a self‑verifying public pack (protocol/specs + SHA‑256 ledger + fingerprint) plus an optional link to private evidence via ciphertext hashes (anchors).

## Contribution (what this repo adds)

Unlike audit‑trail proposals that focus on logging alone, Echo‑Lite focuses on the missing operational layer:

1) **Public, self‑verifying pack**: `public_kit/PUBLIC_PACK/` + `LEDGER__sha256.txt` + `FINGERPRINT.txt`.
2) **Strict public/private split**: keep originals in a private vault; publish only redacted excerpts and/or ciphertext hashes (anchors).
3) **Restartability under context loss**: a simple handshake flow that always begins from canonical files + ledger/fingerprint.
4) **Reproducible checks**: scripts + CI to enforce integrity and “safe to publish” constraints.

## Related work / context

Echo‑Lite is adjacent to tamper‑evident ledgers and transparency logs, as well as proposals for LLM accountability via audit trails. Our focus is the operational packaging layer: versioning, redaction, and evidence handling for real‑world, decentralized collaboration.

---

## Repository layout

This repository intentionally separates:
- `public_kit/` — the **public kit** (protocol, governance templates, ledger, fingerprint)
- `tools/` — optional minimal CLI tooling (validation, hashing, ledger, redaction, stack pack, voting helper)

> Publish only what is safe. Keep originals (PDFs/exports/IDs) **private**.

## Maintainer
- Marcin Łyczak (ORCID: 0000-0001-6795-1749)

## Quickstart (safe public publishing)
1) Start with `public_kit/PUBLIC_PACK/`.
2) Keep your real evidence in a separate **private vault** (see `public_kit/PRIVATE_VAULT_TEMPLATE/`).
3) Before each public release/tag:
   - regenerate `public_kit/PUBLIC_PACK/LEDGER__sha256.txt`
   - regenerate `public_kit/PUBLIC_PACK/FINGERPRINT.txt`

**Definition:** `FINGERPRINT.txt = sha256(LEDGER__sha256.txt)`.

## Funding / donations
- Donation options (placeholders): `public_kit/PUBLIC_PACK/SUPPORT__BILINGUAL.md`
- Suggested transparency policy: `public_kit/PUBLIC_PACK/governance/FUNDS_POLICY.template.md`

## License
MIT.

Polish README: `README.pl.md`

## Start here
- `docs/START_HERE.md` (EN)
- `docs/START_HERE.pl.md` (PL)
- `docs/FAQ.md` (EN/PL)

## CI
This repo ships a GitHub Actions workflow that verifies PUBLIC_PACK integrity on PRs/pushes (`.github/workflows/ci.yml`).
