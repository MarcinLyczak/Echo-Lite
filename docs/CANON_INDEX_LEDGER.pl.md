# CANON → INDEX → LEDGER

Ten dokument wyjaśnia wzorzec **CANON → INDEX → LEDGER** używany w workflow typu Echo‑Lite / Echo‑Channel.

Wzorzec jest celowo prosty:
- **CANON** zamraża *co masz* (niezmienny snapshot),
- **INDEX** tłumaczy *co to znaczy* (manifest dla człowieka),
- **LEDGER + FINGERPRINT** daje *weryfikowalność* (integralność SHA‑256).

To jest praktyczny rdzeń hasła: **„prawda mieszka w artefaktach (plikach + hashach), nie w pamięci chatu”.**

---

## 1) Definicje

### CANON
**Niezmienny katalog snapshot** z artefaktami (pliki/załączniki), które mogą być potrzebne jako dowód.

Zasady:
- **Nie mutuj CANON.** Jeśli cokolwiek się zmienia → robisz **nowy snapshot**.
- Nazwy trzymaj czytelne: krótko + timestamp.

### INDEX
**Manifest dla człowieka** (Markdown/JSON) opisujący:
- co jest czym,
- źródło (skąd to przyszło),
- dlaczego to ważne,
- daty, relacje między plikami,
- opcjonalnie: wskaźniki na hashe / anchory.

Sam INDEX nie jest kryptograficzny; staje się audytowalny, gdy jest ujęty w ledgerze.

### LEDGER
Plik `LEDGER__sha256.txt`, który zawiera linie:
- `SHA256  relative/path/to/file`

Ledger ma być **deterministyczny**:
- stała kolejność (sortowanie ścieżek),
- kanoniczne nowe linie (`\n`),
- zero „magii” w formacie.

### FINGERPRINT
Jednowierszowe zobowiązanie:

- `FINGERPRINT = sha256(LEDGER__sha256.txt)`

To jest hash, który możesz podać w mailu / poście / podpisie.

---

## 2) Po co to

- Możesz udowodnić **dokładny zestaw plików** posiadany w chwili snapshotu.
- Możesz publikować **same hashe** (lub hashe ciphertextu) i trzymać oryginały prywatnie.
- Zmniejszasz pole do manipulacji narracją: weryfikacja nie wymaga wiary w opis.

---

## 3) Metapoziom (mapowanie)

W `docs/LEVELS_7.md` ten wzorzec odpowiada:
- **L3 — Artifact ledger (CANON/INDEX/LEDGER)**

Typowo:
- **L2 (KLAM)** = integralność logu interakcji (`Ht.jsonl`, łańcuch hashy).
- **L3 (CANON/INDEX/LEDGER)** = integralność artefaktów (pliki/załączniki).

---

## 4) Minimalny przepis (CLI)

### Ledger dla snapshotu CANON

```bash
python3 tools/tools/echo_ledger.py make /sciezka/do/CANON_SNAPSHOT \
  --out /sciezka/do/CANON_SNAPSHOT/30_LEDGER/LEDGER__sha256.txt

python3 tools/tools/echo_ledger.py verify \
  /sciezka/do/CANON_SNAPSHOT/30_LEDGER/LEDGER__sha256.txt \
  --root /sciezka/do/CANON_SNAPSHOT
```

### Fingerprint

```bash
sha256sum /sciezka/do/CANON_SNAPSHOT/30_LEDGER/LEDGER__sha256.txt | awk '{print $1}'
```

### Najczęstszy błąd

Nie edytuj starego CANON.
Zamiast tego kopiuj do nowego folderu i przebuduj ledger/fingerprint.

Jeśli chcesz helper „w jednym”, zobacz: `tools/tools/echo_sync.py` i `tools/docs/ECHO_SYNC.md`.
