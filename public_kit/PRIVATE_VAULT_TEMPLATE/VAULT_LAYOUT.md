# Suggested private vault layout

This is one workable layout. Adjust freely.

```
00_CANON/        # your frozen snapshots / canon packs
10_EVIDENCE/     # originals (PDFs/scans/exports) — never publish
20_INDEX/        # your index.md / manifest notes
30_LEDGER/       # LEDGER__sha256.txt for the vault
40_LOGS/         # H_t logs (JSONL), tool outputs
90_ARCHIVE/      # retired versions
```

**Tip:** If you want to publish anchors, prefer anchors of encrypted artefacts (ciphertext) to reduce membership leakage.
