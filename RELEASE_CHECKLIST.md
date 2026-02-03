# Echo‑Lite — Release checklist (public)

Use this before every public tag/release.

## 1) Privacy / PII scan
- Confirm your **private vault is NOT in the repo**.
- Run a quick scan for accidental leaks (adjust patterns to your risk model):
  - `grep -RInE "PESEL|passport|@|tel\\.|phone|address" . --exclude-dir=.git --exclude=RELEASE_CHECKLIST.md --exclude=PUBLISHING_GUIDE.md`

## 2) Public pack integrity (ledger + fingerprint)
Recommended (one command):
- `bash scripts/update_public_pack.sh`

Then verify:
- `bash scripts/verify_public_pack.sh`

Definition: `FINGERPRINT.txt = sha256(LEDGER__sha256.txt)`.

## 3) Optional: signing
- Sign commits/tags with Git (GPG/SSH signing) if you want a stronger authorship trail.
- Avoid public PDF "qualified signature" artefacts if they embed sensitive identifiers.

## 4) Donation placeholders
- If you publish donation addresses, fill:
  - `public_kit/PUBLIC_PACK/SUPPORT__BILINGUAL.md`
  - `public_kit/PUBLIC_PACK/governance/FUNDS_POLICY.template.md`

## 5) Tag + release
- Create a git tag (e.g. `v0.2.2`).
- Attach a release note that links to:
  - `public_kit/PUBLIC_PACK/LEDGER__sha256.txt`
  - `public_kit/PUBLIC_PACK/FINGERPRINT.txt`
