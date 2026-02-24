# Zawiadomienia o treściach zewnętrznych (third‑party)

Ten plik śledzi **treści zewnętrzne** (kod, dane, PDF-y, obrazy itp.) dołączone do repo
oraz zapisuje ich pochodzenie/licencję.

Jeśli pozycja ma status **UNKNOWN**, traktuj ją jako “nie publikować” dopóki nie wyjaśnisz praw.

---

## Polityka

- Preferuj: *link do źródła zewnętrznego* + trzymaj w repo tylko hashe.
- Jeśli musisz vendorować plik zewnętrzny: dopisz licencję i atrybucję tutaj.
- Nie kopiuj kodu z innych repo bez sprawdzenia licencji i zachowania notice’ów.

---

## Inwentarz

### Artefakty nie‑kodowe

| Ścieżka | Co to jest | Licencja / źródło | Status |
|---|---|---|---|
| `tools/docs/heritage/_EchoTrajectory_Manifest_v1.0-1.pdf` | „EchoTrajectory Manifest” (artefakt heritage). Linia `Author: Robert Jordan (Q‑017)` to **kryptonim/pseudonim projektu** (zob. `tools/docs/heritage/README.md`). | **Artefakt projektu**. Jeśli w Twojej kopii nie masz pewności co do pochodzenia: trzymaj prywatnie i publikuj **same hashe** (zob. `docs/AUTHORSHIP_EVIDENCE.pl.md`). | PROJECT |

### Zależności kodowe

Skrypty w `tools/` używają wyłącznie standardowej biblioteki Pythona (w repo nie ma vendorowanych paczek).
Jeśli dodasz zależności później, dopisz je tutaj.
