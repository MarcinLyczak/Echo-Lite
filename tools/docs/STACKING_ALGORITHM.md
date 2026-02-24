# Stacking algorithm (evidence → excerpt → claims → action)

“Stacking” means building a **layered artefact** from a private source, so that you can share a useful part
(publicly or with a reviewer) without disclosing the whole vault.

The stack is *not* about persuasion. It is about:
- **traceability** (what comes from where),
- **integrity** (hash anchors),
- **risk control** (publish only the minimum).

## The 4-layer stack

1) **L0 — Source (private)**
   - raw transcript / PDF / export
   - stored in your private vault
   - never committed to the public repo

2) **L1 — Redacted excerpt (shareable)**
   - minimal excerpt required to illustrate the point
   - anonymized (names/emails/phones/IDs removed)
   - carries a hash anchor to the private source (SHA-256 of the original)

3) **L2 — Claims table (explicit)**
   - list claims derived from the excerpt
   - tag each as:
     - SUPPORTED (points to an artefact hash)
     - PLAUSIBLE
     - UNKNOWN / NEEDS DATA

4) **L3 — Action / decision**
   - what you will do next, and what you will *not* do
   - constraints, assumptions, risk level (L0–L5 from `docs/LEVELS_PUBLIC.md`)

## Minimal file layout (stack pack)

A stack pack is a small folder you can commit safely:

```
stacks/<name>/
  10_redacted.txt
  20_claims.md
  30_actions.md
  SHA256SUMS.txt
```

Optional (private-only):
- `00_raw.*` (DO NOT COMMIT)

## Hash anchors: what to hash

- `source_sha256`: SHA-256 of the original private file (L0)
- `excerpt_sha256`: SHA-256 of the redacted excerpt you publish (L1)
- `pack_root_sha256`: SHA-256 of the pack file list + hashes (optional)

## Tool support

This repo ships a helper:

```bash
python3 tools/tools/echo_stack.py make --in transcript.txt --out stacks --name demo --no-raw
```

You are expected to **manually review** redaction results before publishing.

## One concrete workflow (reviewer example)

1) Pick a short transcript slice (e.g., 40–120 lines).
2) Run `echo_stack.py` with `--no-raw`.
3) Edit `10_redacted.txt` until it contains no personal identifiers.
4) Fill `20_claims.md` with 5–15 bullet claims (SUPPORTED/PLAUSIBLE/UNKNOWN).
5) Fill `30_actions.md` with “what this proves / what it does not prove / next steps”.
6) Commit the stack pack.
