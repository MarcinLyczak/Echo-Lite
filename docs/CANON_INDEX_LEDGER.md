# CANON → INDEX → LEDGER

This document explains the **CANON → INDEX → LEDGER** pattern used in Echo-Lite / Echo-Channel style workflows.

The pattern is intentionally simple:
- **CANON** freezes *what you have* (immutable snapshot),
- **INDEX** explains *what it means* (human manifest),
- **LEDGER + FINGERPRINT** makes it *verifiable* (SHA-256 integrity).

It is the practical core of the phrase: **“truth lives in artefacts.”**

---

## 1) Definitions

### CANON
An **immutable snapshot directory** of artefacts (files/attachments) you may need to prove later.

Rules:
- **Never mutate CANON.** If anything changes, create a **new snapshot directory**.
- Keep CANON readable: short names + timestamps.

### INDEX
A **human-readable manifest** (Markdown/JSON) describing:
- what each artefact is,
- origin (where it came from),
- why it matters,
- dates, links between items,
- and optionally: pointers to hashes / anchors.

INDEX is not a cryptographic object by itself; it becomes auditable when its file is included in the ledger.

### LEDGER
A file named `LEDGER__sha256.txt` that lists:
- `SHA256  relative/path/to/file`

The ledger must be **deterministic**:
- stable ordering (sorted paths),
- canonical newlines (`\n`),
- no hidden “smart” formatting.

**Cross‑platform note (Windows).** If Git converts `\n` to `\r\n` (e.g., via `core.autocrlf`), the ledger hash changes and the fingerprint check will fail. This repo includes `.gitattributes` to force `LEDGER__sha256.txt` to use LF. If you still see mismatches, convert the ledger back to LF and regenerate `FINGERPRINT.txt`.

### FINGERPRINT
A single-line commitment:

- `FINGERPRINT = sha256(LEDGER__sha256.txt)`

This is the “one hash to tweet/send in email” value.

---

## 2) Why this matters

- You can prove **the exact set of files** you had at the time of the snapshot.
- You can publish **only hashes** (or ciphertext hashes) while keeping the originals private.
- You reduce the “he said / she said” problem: people can verify integrity without trusting your narration.

---

## 3) Meta-level mapping

In `docs/LEVELS_7.md`, this pattern corresponds to:
- **L3 — Artifact ledger (CANON/INDEX/LEDGER)**

Typically:
- **L2 (KLAM)** = log integrity for interaction logs (`Ht.jsonl`, hash chaining).
- **L3 (CANON/INDEX/LEDGER)** = artefact integrity for files/attachments.

---

## 4) Minimal recipe (CLI)

### Build a ledger for a CANON snapshot

```bash
python3 tools/tools/echo_ledger.py make /path/to/CANON_SNAPSHOT \
  --out /path/to/CANON_SNAPSHOT/30_LEDGER/LEDGER__sha256.txt

python3 tools/tools/echo_ledger.py verify \
  /path/to/CANON_SNAPSHOT/30_LEDGER/LEDGER__sha256.txt \
  --root /path/to/CANON_SNAPSHOT
```

### Compute a fingerprint

```bash
sha256sum /path/to/CANON_SNAPSHOT/30_LEDGER/LEDGER__sha256.txt | awk '{print $1}'
```

### Avoid the most common failure mode

Do **not** edit old CANON snapshots.
Instead, copy to a new folder and rebuild the ledger/fingerprint.

If you need an integrated helper, see `tools/tools/echo_sync.py` and `tools/docs/ECHO_SYNC.md`.
