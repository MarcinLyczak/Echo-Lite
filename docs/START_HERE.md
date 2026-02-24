# Start here (Echo‑Lite)

Pick one of the three tracks.

## Track A — I only want a safe public repo (no tooling)

1) Publish `public_kit/PUBLIC_PACK/` as a GitHub repo.
2) Keep originals in a private vault (outside git).
3) Before each release: update `LEDGER__sha256.txt` and `FINGERPRINT.txt`.

## Track B — I want minimal tooling (recommended)

1) Keep this repo public (code + specs).
2) Keep your private vault elsewhere.
3) Use `tools/tools/echo_ledger.py` to generate/verify ledgers.
4) Use `tools/tools/redact.py` + `tools/tools/echo_stack.py` for public excerpts.

## Track C — I’m an auditor/reviewer

1) Check `public_kit/PUBLIC_PACK/FINGERPRINT.txt` matches the ledger.
2) Verify each ledger entry’s SHA‑256.
3) Treat claims as **claims** unless backed by primary evidence.

## Where next

- Artefact map: `docs/ARTIFACT_INDEX.md`
- Case studies: `docs/CASE_STUDIES/`
- Transcripts policy: `docs/TRANSCRIPTS_POLICY.md`

- ARCH‑LEVELS ↔ Echo‑Lite mapping: `docs/ARCH_LEVELS_MAPPING.md`
- CANON → INDEX → LEDGER (explainer): `docs/CANON_INDEX_LEDGER.md` (+ `.pl.md`)
- Public protocol: `public_kit/PUBLIC_PACK/ECHO_LITE__PUBLIC_PROTOCOL__BILINGUAL.md`
- Publishing guide: `tools/docs/PUBLISHING_GUIDE.md`
- Spec: `tools/spec/ECHO_LITE_SPEC__v0.1__2026-01-29.md`
- Design note (meta‑operator coupling): `docs/COUPLING_NOTES.md`
- Authorship proof / commit‑reveal: `docs/AUTHORSHIP_EVIDENCE.md`
- Anchors (public commitments): `anchors/`
- Evidence folder: `evidence/`
- Third‑party notices: `THIRD_PARTY_NOTICES.md`
