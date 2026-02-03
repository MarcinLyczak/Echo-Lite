# Echo‑Lite — Governance (Core + Extensions) (EN/PL)

## EN — Governance

### Why governance exists
Echo‑Lite is designed to be forkable and decentralized. Governance here is **minimal**: just enough to prevent silent protocol capture.

### CORE (hard rules)
CORE rules require the strict voting threshold defined in `governance/VOTE_POLICY.md`.
Typical CORE elements:
- definition of `LEDGER__sha256.txt` and `FINGERPRINT.txt`
- threat model scope
- rules about what is publishable vs private

### EXTENSIONS (soft modules)
Everything else is an extension: optional tools, helper scripts, additional schemas.
Extensions can evolve faster, but must remain compatible with CORE.

### Council (optional)
If you choose a council, use `governance/COUNCIL.template.json` and identify members by **public‑key fingerprints**.

### Change process (recommended)
1) Propose a change as a PR with a clear diff.
2) Cooling‑off period (at least 24h for CORE).
3) Vote (CORE threshold: quorum ≥ 2/3 and YES ≥ 2/3 of eligible weight).
4) Merge → regenerate ledger → tag a release.

---

## PL — Governance

### Po co governance
Echo‑Lite ma być forkowalne i bez centrum. Governance jest tu **minimalne**: ma tylko blokować ciche przejęcie protokołu.

### CORE (twarde reguły)
Zmiany CORE wymagają progu z `governance/VOTE_POLICY.md`.
Przykłady CORE:
- definicja `LEDGER__sha256.txt` oraz `FINGERPRINT.txt`
- zakres threat modelu
- reguły co wolno publikować, a co musi zostać w vault

### EXTENSIONS (miękkie moduły)
Reszta to extension: narzędzia, skrypty, dodatkowe schematy.
Extensions mogą ewoluować szybciej, ale muszą pozostać kompatybilne z CORE.

### Rada (opcjonalna)
Jeżeli chcesz radę, użyj `governance/COUNCIL.template.json` i identyfikuj członków po **fingerprintach kluczy publicznych**.

### Proces zmian (zalecany)
1) Propozycja jako PR z czytelnym diffem.
2) Okres ostygnięcia (min. 24h dla CORE).
3) Głosowanie (CORE: quorum ≥ 2/3 oraz YES ≥ 2/3 wagi).
4) Merge → odśwież ledger → release/tag.
