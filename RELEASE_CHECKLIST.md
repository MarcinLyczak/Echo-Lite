# Echo-Lite — Release checklist (public)

Use this before every public tag/release.

## 1) Privacy / PII scan

- Confirm your **private vault is NOT in the repo**.
- Run a quick scan for accidental leaks (adjust patterns to your risk model):

```bash
grep -RInE "PESEL|passport|@|tel\\.|phone|address|student_id|case_id" . \
  --exclude-dir=.git \
  --exclude=RELEASE_CHECKLIST.md \
  --exclude=PUBLISHING_GUIDE.md
```

- Sanity check for accidental duplicates like "(1)" / "kopia":

```bash
git ls-files | grep -E "\\(1\\)|kopia|copy" || true
```

## 2) Public pack integrity (ledger + fingerprint)

Recommended:

```bash
bash scripts/update_public_pack.sh
bash scripts/verify_public_pack.sh
```

Definition: `FINGERPRINT.txt = sha256(LEDGER__sha256.txt)`.

## 3) Optional: log hygiene

If you publish synthetic `H_t` examples:

- Validate them: `python3 tools/tools/echo_ht_validate.py ...`
- If you use `echo_compute_f2.py`, either:
  - fill `F2` in the example log, or
  - explain why `F2` remains manual.

## 4) Optional: signing

- Sign commits/tags with Git (GPG/SSH signing) if you want a stronger authorship trail.
- Avoid publishing PDF “qualified signatures” if they embed sensitive identifiers.

## 5) Donation placeholders

- If you publish donation addresses, fill:
  - `public_kit/PUBLIC_PACK/SUPPORT__BILINGUAL.md`
  - `public_kit/PUBLIC_PACK/governance/FUNDS_POLICY.template.md`

## 6) Tag + release

- Create a git tag (e.g. `v0.2.4`).
- Attach a release note that links to:
  - `public_kit/PUBLIC_PACK/LEDGER__sha256.txt`
  - `public_kit/PUBLIC_PACK/FINGERPRINT.txt`
