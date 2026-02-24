# Echo‑Lite (Public Kit + Tools)

## What this is (in one paragraph)

Echo‑Lite provides an operational, public‑safe, tamper‑evident workflow for human–AI work when context can be lost (session resets, fragmented threads, tool changes). Instead of relying on “memory”, it anchors collaboration to artefacts: a self‑verifying public pack (protocol/specs + SHA‑256 ledger + fingerprint) plus an optional link to private evidence via ciphertext hashes (anchors).

## What this is (and what it is not)

ECHO Lite is a protocol + tooling for **auditable, decentralized human↔AI collaboration** that remains verifiable even when a single platform resets history, changes policies, or silently edits logs.

**Not an interrogation tool.**  
ECHO Lite is not designed for coercion, surveillance, “questioning”, or extracting confessions from people. It is meant for voluntary, transparent collaboration with integrity proofs.

See:
- `docs/LEVELS_7.md` — the 7-level operational maturity model
- `docs/USE_POLICY.md` — non-coercive use policy and boundaries
- `docs/DEPLOYMENT.md` — deployment requirements (tests, backups, time anchors)
- `docs/GOVERNANCE.md` — roles: maintainers, release manager, time-anchor operator, liaison, foundation model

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


## Documentation (where to start)


- Artefact map: `docs/ARTIFACT_INDEX.md`
- Case studies: `docs/CASE_STUDIES/`
- Transcripts policy: `docs/TRANSCRIPTS_POLICY.md` (keep raw transcripts private)
- Start: `docs/START_HERE.md`
- Design note (meta‑operator coupling): `docs/COUPLING_NOTES.md`
- Authorship proof / commit‑reveal: `docs/AUTHORSHIP_EVIDENCE.md`
- Timeline (draft): `docs/TIMELINE.md`
- Third‑party artefacts/licences: `THIRD_PARTY_NOTICES.md`
- Acknowledgements: `docs/ACKNOWLEDGEMENTS.md`
- Provenance + sign-off (who approved what): `docs/PROVENANCE_AND_SIGNOFF.md`
- Heritage (optional, may be kept private): `tools/docs/heritage/README.md` (includes stylized historical artefacts; publish hashes only if needed)

