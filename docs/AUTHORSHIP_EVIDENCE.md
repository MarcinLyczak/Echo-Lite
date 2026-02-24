# Authorship proof / proof of existence in time (without revealing content)

This document describes practical ways to:
- keep originals private (do not publish plaintext),
- while still having a **verifiable proof** that a file/bundle existed at a given time.

This is the classic **commit‑reveal** pattern: publish a commitment (hash and/or ciphertext), and later reveal content/keys if you choose.

> Note: this is not legal advice. These are technical practices that help because they produce verifiable facts.

---

## Variant 0 (minimal): publish only a hash

1) Keep originals in a private vault (outside the repo).
2) Compute SHA‑256 and commit it (e.g., `evidence/BIGFILE.sha256`).
3) Create a release/tag to get a public timestamp.

Pros: minimal.  
Cons: the hash alone does not give an *independent* timestamp beyond hosting timestamps.

---

## Variant 1 (recommended): hash + encrypted artefact (commit‑reveal)

### Step 1: make a bundle
Pack a large file (or set of files) into one archive:

- Linux/macOS:
```bash
tar -caf evidence_bundle.tar.zst BIGFILE.txt
```

- Alternative (ZIP):
```bash
zip -9 evidence_bundle.zip BIGFILE.txt
```

### Step 2: encrypt (pick 1)
- `age` (password):
```bash
age -p -o evidence_bundle.tar.zst.age evidence_bundle.tar.zst
```

- `gpg` (AES256, password):
```bash
gpg --symmetric --cipher-algo AES256 -o evidence_bundle.tar.zst.gpg evidence_bundle.tar.zst
```

- `7z` (password + hide file names):
```bash
7z a -t7z -mhe=on -p evidence_bundle.7z evidence_bundle.tar.zst
```

### Step 3: compute SHA‑256 of the ciphertext
- Linux:
```bash
sha256sum evidence_bundle.tar.zst.gpg > evidence_bundle.tar.zst.gpg.sha256
```

- macOS:
```bash
shasum -a 256 evidence_bundle.tar.zst.gpg > evidence_bundle.tar.zst.gpg.sha256
```

- Windows (PowerShell):
```powershell
Get-FileHash .\evidence_bundle.tar.zst.gpg -Algorithm SHA256 | Format-List > evidence_bundle.tar.zst.gpg.sha256
```

### Step 4: what to commit
- always: the `*.sha256` file,
- optional: the ciphertext (`*.age`, `*.gpg`, `*.7z`) if you want it to be fetchable by anyone (without the key).

Never: plaintext, passwords, decryption keys.

---

## Variant 1b (practical): anchor hashes in one place

Besides `evidence/*.sha256`, it helps to maintain a small “anchor” file that binds:
- the public pack fingerprint (from `public_kit/PUBLIC_PACK/FINGERPRINT.txt`)
- and your ciphertext hashes.

This repo includes a ready template: `anchors/ANCHOR_PUBLIC.json`.

Workflow:
1) Fill `anchors/ANCHOR_PUBLIC.json`:
   - `canonical_release_fingerprint`: copy from `public_kit/PUBLIC_PACK/FINGERPRINT.txt`,
   - `ciphertext_hashes`: insert SHA‑256 values from `evidence/*.sha256`.
2) Commit.
3) (optional) also record the same anchor in `tools/docs/echo_rebirth/ANCHORS_PUBLIC__2026-02-18.txt`.

---

## Variant 2 (stronger): signed tag on the proof commit

After adding `evidence/` and anchors, create a **signed tag** (GPG):

```bash
git tag -s GENESIS_PROOF -m "Add evidence anchor + hashes"
git tag -v GENESIS_PROOF
```

---

## Variant 3 (independent timestamp): Rekor / OTS / RFC3161 (optional)

If you want “existed before date X” beyond GitHub timestamps:

- **Sigstore Rekor** (transparency log): https://docs.sigstore.dev/logging/overview/
- **OpenTimestamps**: https://opentimestamps.org/
- **RFC 3161 TSA**: https://www.rfc-editor.org/rfc/rfc3161

---

## “Make it the first hash of the repo?” — what’s possible

- If the repo already has history, you can’t attach new content to the *initial commit* without rewriting history.
- Practical alternative:
  1) add `evidence/` now (hash/ciphertext),
  2) create a signed tag (e.g. `GENESIS_PROOF`) on that commit,
  3) optionally add an independent timestamp (Rekor / OTS / RFC3161).

If you truly want “first commit = proof”, create a tiny separate repo (e.g. `echo-lite-genesis`) whose first commit contains only the proof, then link to it from the main repo.

---

## Checklist (minimum viable)

1) Hash (`.sha256`) + (optional) ciphertext in repo  
2) `anchors/ANCHOR_PUBLIC.json` filled with pack fingerprint + hashes  
3) Signed tag on the proof commit (optional, recommended)  
4) GitHub release (public date)  
5) (optional) Rekor / OTS / RFC3161
