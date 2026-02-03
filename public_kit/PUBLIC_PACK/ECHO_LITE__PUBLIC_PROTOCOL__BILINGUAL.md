# Echo‑Lite — Public Protocol (EN/PL)

## EN — Protocol

### Goal
Create a **tamper‑evident** and **public‑safe** record of work:
- publish **only** the protocol/specs + redacted excerpts + hashes,
- keep sensitive originals (PDFs, exports, IDs) in a **private vault**.

### Definitions (minimal)
- **VAULT (private):** your original materials; never pushed to public git history.
- **PUBLIC PACK (public):** templates/specs + safe excerpts + hash ledger.
- **LEDGER:** `LEDGER__sha256.txt` listing SHA‑256 hashes of files in the public pack.
- **FINGERPRINT:** `sha256(LEDGER__sha256.txt)` stored as `FINGERPRINT.txt`.
- **ANCHOR (optional):** a JSON record linking the public fingerprint to ciphertext hashes of your private vault.

### Levels (operational escalation)
Use levels to classify **the move you are about to make**, not people:
- **L0** raw scratch (never publish)
- **L1** structured notes
- **L2** extracted claims (mark supported/plausible/unknown)
- **L3** internal action draft (low stakes)
- **L4** external draft (medium stakes)
- **L5** publish / legal / reputational (high stakes; needs strongest trace)

### Minimal workflow
1) **Create a public repo** from `PUBLIC_PACK/`.
2) **Create a private vault** outside that repo (use `PRIVATE_VAULT_TEMPLATE/`).
3) When you receive/generate sensitive materials:
   - store them in the private vault,
   - (optional) encrypt them,
   - publish only ciphertext hashes and/or a short attestation.
4) If you need to show an excerpt:
   - redact it manually,
   - publish only the redacted excerpt.
5) Regenerate `LEDGER__sha256.txt` and `FINGERPRINT.txt` before each public release/tag.
6) For any protocol change: publish the **diff**, update ledger, and tag a release.

### Rules of publication
- Never publish raw PDFs/exports/IDs.
- Do not treat model outputs as evidence by default.
- For L5 outputs: include a decision record (who/when/why) + full hash trace.

---

## PL — Protokół

### Cel
Utworzyć **nienaruszalny w praktyce** i **bezpieczny publicznie** zapis pracy:
- publikujesz **tylko** protokół/specyfikację + zanonimizowane wycinki + hashe,
- wrażliwe oryginały (PDF, eksporty, identyfikatory) trzymasz w **prywatnym vault**.

### Definicje (minimalne)
- **VAULT (prywatny):** oryginały; nigdy nie trafiają do publicznej historii gita.
- **PUBLIC PACK (publiczny):** szablony/specyfikacja + bezpieczne wycinki + ledger.
- **LEDGER:** `LEDGER__sha256.txt` — lista hashy SHA‑256 plików w public pack.
- **FINGERPRINT:** `sha256(LEDGER__sha256.txt)` zapisany w `FINGERPRINT.txt`.
- **ANCHOR (opcjonalny):** JSON wiążący fingerprint z hashami ciphertextu prywatnego vault.

### Poziomy (eskalacja operacyjna)
Poziomy klasyfikują **ruch**, który chcesz wykonać — nie ludzi:
- **L0** surowy szkic (nie publikuj)
- **L1** notatka uporządkowana
- **L2** ekstrakcja tez (supported/plausible/unknown)
- **L3** szkic działania (niskie ryzyko)
- **L4** szkic zewnętrzny (średnie ryzyko)
- **L5** publikacja / prawo / reputacja (wysokie ryzyko; najsilniejszy ślad)

### Minimalny workflow
1) **Tworzysz publiczne repo** z `PUBLIC_PACK/`.
2) **Tworzysz prywatny vault** poza repo (wg `PRIVATE_VAULT_TEMPLATE/`).
3) Gdy pojawiają się wrażliwe materiały:
   - trzymasz je w prywatnym vault,
   - (opcjonalnie) szyfrujesz,
   - publikujesz tylko hashe ciphertextu i/lub krótkie oświadczenie.
4) Jeśli musisz pokazać fragment:
   - robisz redakcję ręcznie,
   - publikujesz tylko wersję zanonimizowaną.
5) Przed każdą publikacją/tagiem odświeżasz `LEDGER__sha256.txt` oraz `FINGERPRINT.txt`.
6) Dla każdej zmiany protokołu: publikujesz **diff**, aktualizujesz ledger i robisz release.

### Zasady publikacji
- Nigdy nie publikuj surowych PDF‑ów/eksportów/identyfikatorów.
- Domyślnie nie traktuj outputu modelu jako dowodu.
- Dla L5: dodaj decyzję (kto/kiedy/dlaczego) + pełną ścieżkę hashy.
