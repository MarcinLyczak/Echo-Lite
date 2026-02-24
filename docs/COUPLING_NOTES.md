# Design note: meta‑operator coupling

This note documents the **origin ideas** behind Echo‑Lite and separates “known building blocks” from the **new workflow/synthesis**.

> **Meta‑operator coupling**: the goal is to measure and (in a limited sense) steer the coupling between a model and a human.
> The concept comes from a feedback‑loop intuition: human ↔ model ↔ artefacts.
> In this repo it is implemented as a practical placeholder: simple signals + minimal tools that make work reconstructible.

## What is “the project idea” (not a claim on cryptography)

1) **Coupling through artefacts**  
   Instead of relying on model “memory”, coupling is implemented via:
   - a public, self‑verifying pack (spec + SHA‑256 ledger + fingerprint),
   - a private vault holding originals (outside git),
   - explicit public↔private linking via ciphertext hashes / manifests.

2) **“Instance detection” via a pack fingerprint**  
   The public pack fingerprint (hash of the ledger) acts as a version identifier: it lets you quickly tell
   which instance/release you are on and whether files were swapped.

3) **Hash‑chain for H_t logs (tamper‑evidence)**  
   The JSONL log is reinforced by hashes (e.g., `msg_sha256`) to cheaply detect post‑hoc edits.

4) **Levels / progress (L_t)**  
   `L_t` is a user‑facing number: “how mature is my evidence/audit practice”.
   It is not a formal certification, just a practical progress signal.

## What is prior art / standard practice

Echo‑Lite **does not claim ownership** of cryptographic primitives:
- SHA‑256 checksums,
- hash chaining / tamper‑evident logs,
- signed commits/tags in Git,
- public transparency logs (e.g., Rekor) and timestamping (RFC 3161 / OpenTimestamps).

If there is novelty, it’s in the **composition**: using these blocks as a human–AI workflow.

## How to describe contribution safely

Suggested wording (README/paper‑friendly):

- **Contribution**: an operational protocol + minimal tools for building a publicly verifiable trail of human–AI work,
  with a hard public/private split and optional reconstruction/proof steps.
- **Inspiration**: standard practices (hash ledger, signed tags, transparency logs, timestamping) used as building blocks.
- **Scope**: no claims on primitives (SHA‑256, Git, etc.); no promise of formal security.

## Note on LLM assistance

You can add an “Acknowledgements” section:

- parts of the text/code were produced iteratively with help from LLMs (ChatGPT),
- final selection, integration, project decisions, and publication responsibility remain with the repo author.

This is usually safer than listing a model as a legal/academic co‑author.

## Next

- For a commit‑reveal authorship proof without revealing content: see `docs/AUTHORSHIP_EVIDENCE.md`.
- For third‑party artefacts/licences inventory: see `THIRD_PARTY_NOTICES.md`.
## Pseudonyms and codenames (Robert Jordan)

Some artefacts (e.g., `_EchoTrajectory_Manifest_v1.0-1.pdf`) contain the line:

- `Author: Robert Jordan (Q‑017)`

In this project it is a **codename/pseudonym** (a literary reference to the character “Robert Jordan” in Hemingway’s *For Whom the Bell Tolls*).
It is not meant to indicate third‑party authorship or affiliation.

If you ship such artefacts publicly, keep this note in `tools/docs/heritage/README.md` to avoid confusion.
