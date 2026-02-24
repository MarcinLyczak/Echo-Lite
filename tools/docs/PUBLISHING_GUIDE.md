# Publishing guide (public-safe)

This repo is meant to be **public**. Keep your sensitive material out of Git history.

## Two roots: TOOLS (public) vs VAULT (private)

- **TOOLS (public)**: this repository (code + specs + synthetic examples).
- **VAULT (private)**: your PDFs, NDAs, scans, exports, raw transcripts, anything with personal/legal data.

Recommended layout on disk:

```
~/echo-lite-tools/          # this repo (public)
~/ECHO_VAULT_PRIVATE/       # private data (never publish)
```

The tools can work on the private vault by passing paths explicitly, e.g.:

```bash
python3 tools/tools/echo_ledger.py make ~/ECHO_VAULT_PRIVATE --out ~/ECHO_VAULT_PRIVATE/30_LEDGER/LEDGER__sha256.txt
```

## What to publish (safe)

- Code (`tools/`), specs (`spec/`), synthetic examples (`examples/`).
- Operational docs (`docs/`).
- Optional: **hash anchors** (SHA-256) for private artefacts (without uploading the artefacts).

**Privacy note on hashes:** SHA‑256 is one‑way, but publishing hashes can still leak *membership* ("I have this exact file")
if someone already has candidates to compare against. If that matters, publish hashes of **encrypted files**
(ciphertext) or keep plaintext hashes private and publish only a signed attestation.

## What NOT to publish (keep private)

- PDFs (NDA, court filings, emails, scans), ZIP exports, encrypted containers.
- Any document containing personal data of you or third parties.
- Private keys, tokens, credentials.

This repository ships with a defensive `.gitignore` to reduce accidents — still, always review `git status`.

## Minimal “proof without disclosure” pattern

If you want to show that an artefact exists (e.g. an NDA from March) without publishing it:

1) Keep the original private.
2) Publish only:
   - `evidence/ORIGINALS_SHA256.txt` with the file hash
   - `evidence/ATTESTATION_TEMPLATE.md` filled in (a short statement that you hold the original)
   - optionally a **public charter/extract** in `docs/charters/` (no signature, no personal certificate data)

## Anonymizing a transcript snippet (public example)

Use **stack packs** (see `docs/STACKING_ALGORITHM.md`):

```bash
python3 tools/tools/echo_stack.py make --in transcript.txt --out stacks --name demo --no-raw
```

Then review `stacks/demo/10_redacted.txt` manually, and only commit what is safe.

## Pre-flight checklist before pushing

- If you have ripgrep (exclude this guide):
  - `rg -n "PESEL|passport|@|tel\.|phone|address|student_id|case_id" . --glob '!docs/PUBLISHING_GUIDE.md'`
- If you don't (exclude this guide):
  - `grep -RInE "PESEL|passport|@|tel\\.|phone|address|student_id|case_id" . --exclude-dir=.git --exclude=PUBLISHING_GUIDE.md`
- `git status` is clean except intended files.
- No `*.pdf`, `*.zip`, `*.enc`, `*.asc` staged.

## No-terminal option

If you want a zero-command workflow (for non-technical users), use AutoLog in chat:

- `docs/AUTOLOG_IN_CHAT.md` (EN)
- `docs/AUTOLOG_IN_CHAT.pl.md` (PL)
