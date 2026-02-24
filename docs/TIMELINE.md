# Timeline (draft) — Echo‑Lite / Echo trajectory

This file is a **public‑safe** timeline skeleton.
It helps with:
- telling the origin story,
- separating “standard building blocks” from your workflow/synthesis,
- organising evidence (anchors, hashes, releases).

Tip: when you later recover original transcripts, you don’t need to publish them — publishing a ciphertext hash is enough (see `docs/AUTHORSHIP_EVIDENCE.md`).

> Recommended: tell the story via **artefacts** (see `docs/ARTIFACT_INDEX.md`) and case studies (`docs/CASE_STUDIES/`).

---

## Confirmed milestones (from artefacts in this repo)

- **2025-05-10** — `_EchoTrajectory_Manifest_v1.0-1.pdf` contains an internal timestamp.
- **2026-01-29** — spec + schema files `ECHO_LITE_*__2026-01-29.*` (v0.1).
- **2026-01-31** — `tools/docs/echo_rebirth/ANCHORS_PUBLIC__2026-01-31.txt` (first public anchor set).
- **2026-02-18** — evidence/anchor templates added (`evidence/`, `anchors/`) + “meta‑operator coupling” documentation.

---

## To fill in (your narrative)

### Phase 0 — feedback‑loop intuition
- [YYYY-MM] … (how the coupling idea appeared)
- [YYYY-MM] … (public/private split decision)

### Phase 1 — AutoLog / H_t
- [YYYY-MM] … (first `H_t` / JSONL log)
- [YYYY-MM] … (hash‑chain / `msg_sha256`)

### Phase 2 — Public Pack
- [YYYY-MM] … (SHA‑256 ledger + fingerprint as “instance detection”)
- [YYYY-MM] … (governance / public protocol)

### Phase 3 — audit levels (L_t)
- [YYYY-MM] … (why levels, how they evolve)

### Phase 4 — authorship proof / commit‑reveal
- [YYYY-MM] … (first anchors to private materials)
- [YYYY-MM] … (if used: signed tags / Rekor / OTS)

---

## Minimal “verifiable” standard

For each milestone, try to have at least one of:
- a GitHub tag/release,
- an anchor file in `anchors/`,
- an entry in `tools/docs/echo_rebirth/ANCHORS_PUBLIC__YYYY-MM-DD.txt`,
- a ciphertext hash under `evidence/`.
