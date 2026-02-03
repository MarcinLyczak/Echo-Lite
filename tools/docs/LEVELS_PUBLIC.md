# Echo-Lite levels (public) — L0–L5

This file describes a **public, operational** version of the “levels” idea.
It is meant to help teams (or a solo user) decide **how far to escalate** a session output,
without turning the levels into an ideology.

**Rule of thumb:** levels do not measure people; they only classify **the move you are about to make**.

## L0 — Raw / untrusted scratch
- Output is brainstorming or exploration.
- No claims are treated as facts.
- Do not forward, publish, or rely on it.

## L1 — Structured notes
- You transform L0 into an organized note: bullet points, TODOs, questions.
- Still no factual commitments.

## L2 — Claim extraction
- You list concrete claims and tag each as:
  - **SUPPORTED** (has a source artefact)
  - **PLAUSIBLE** (reasonable but not yet evidenced)
  - **UNKNOWN** (needs data)
- You add source pointers (file names / hashes) for SUPPORTED claims.

## L3 — Action draft (low stakes)
- Drafts for internal use: emails, checklists, workflow steps.
- Must include a short “assumptions” section.
- No irreversible actions.

## L4 — External draft (medium stakes)
- Anything you might send externally (partners, institutions, public posts).
- Requires:
  - artefact citations (file/hash pointers)
  - explicit uncertainty markers
  - a second pass (cooling-off) before sending

## L5 — High-stakes / publish / legal
- Anything that can create legal, reputational, or academic/publication consequences.
- Requires:
  - complete source trace (artefacts + ledger)
  - explicit decision record (who decided, when, why)
  - redaction of personal data
  - preferably: independent review (another human) before release

---

## Mapping to H_t
If your session log is JSONL (`H_t`), each entry can carry a `level` field.
The tooling can enforce `--lmax 5` to keep public usage conservative.
