# Third‑party notices

This file tracks any **third‑party content** shipped with the repository (code, data, PDFs, images, etc.)
and records provenance/licence information.

If an item is listed as **UNKNOWN**, treat it as “do not ship publicly” until resolved.

---

## Policy

- Prefer: *link to external source* + keep only hashes in this repo.
- If you must vendor a third‑party file: include its licence and attribution here.
- Do not copy/paste code from other repositories unless the licence is compatible and you preserve notices.

---

## Inventory

### Non‑code artefacts

| Path | What it is | Licence / source | Status |
|---|---|---|---|
| `tools/docs/heritage/_EchoTrajectory_Manifest_v1.0-1.pdf` | “EchoTrajectory Manifest” (heritage artefact). The `Author: Robert Jordan (Q‑017)` line is a **project codename/pseudonym** (see `tools/docs/heritage/README.md`). | **Project artefact**. If you are unsure about provenance in your copy: keep it private and publish **hashes only** (see `docs/AUTHORSHIP_EVIDENCE.md`). | PROJECT |

### Code dependencies

This repository’s `tools/` scripts use Python standard library only (no vendored third‑party packages in repo).
If you add dependencies later, list them here.
