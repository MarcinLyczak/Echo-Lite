# Spis artefaktów

Echo‑Lite najłatwiej zrozumieć **przez artefakty**, nie przez transkrypty. Ten plik mapuje: „co istnieje” → „dla kogo”.

## Jeśli masz tylko 10 minut

1) Start: `docs/START_HERE.pl.md`
2) Publiczna paczka protokołu: `public_kit/PUBLIC_PACK/`
3) Jak publikować bezpiecznie: `tools/docs/PUBLISHING_GUIDE.md`
4) Notatka projektowa (coupling): `docs/COUPLING_NOTES.pl.md`

## Rdzeń (publiczne artefakty)

### Public Pack (przenośny, samoweryfikujący)

Ścieżka: `public_kit/PUBLIC_PACK/`

- `ECHO_LITE__PUBLIC_PROTOCOL__BILINGUAL.md` — protokół publiczny (co oznaczają tezy i co weryfikować).
- `LEDGER__sha256.txt` — lista SHA‑256 plików paczki (manifest integralności).
- `FINGERPRINT.txt` — SHA‑256 ledgera (jednolinijkowe zobowiązanie).
- `anchors/` — opcjonalne “publiczne zobowiązania” (np. hashe ciphertextu trzymanego prywatnie).

### Specyfikacje (co system deklaruje)

Ścieżka: `tools/spec/`

- `ECHO_LITE_SPEC__v0.1__2026-01-29.md` (+ `.pl.md`)
- `ECHO_TASKLIST__v0.1__2026-01-29.md` (+ `.pl.md`)
- `ECHO_ONEPAGER__internal__2026-01-29.md` (+ `.pl.md`)

### Narzędzia (jak to operacjonalizować)

Ścieżka: `tools/tools/`

- `echo_ledger.py` — generowanie/weryfikacja ledgerów (warstwa integralności).
- `redact.py` — tworzenie publicznie bezpiecznych wycinków z prywatnych materiałów.
- `echo_stack.py` — pakowanie wycinków jako „stacków” z własnymi ledgerami.
- `echo_ht_validate.py` / `echo_ht_report.py` — walidacja/raportowanie AutoLog JSONL (`H_t`).
- `echo_msg_hash.py` — hashowanie wiadomości (wsparcie łańcucha hashy).
- `echo_levels.py` — podsumowanie poziomów (`L_t`) w czasie.
- `echo_recall.py` — szybkie “co ostatnio” na `Ht.jsonl`.

### Dokumentacja użycia

- AutoLog w czacie: `tools/docs/AUTOLOG_IN_CHAT.pl.md` (+ EN)
- Referencja poziomów: `tools/docs/AUDIT_LEVELS.pl.md` (+ EN)
- Metoda hashowania: `tools/docs/HASHING_METHOD.md`
- Bezpieczne publikowanie: `tools/docs/PUBLISHING_GUIDE.md`
- CANON → INDEX → LEDGER (wyjaśnienie): `docs/CANON_INDEX_LEDGER.pl.md` (+ `.md`)

## Case studies (zalecany sposób opowiadania)

Ścieżka: `docs/CASE_STUDIES/`

- Użyj szablonu, żeby opisać: *praca → artefakty → wynik*.
- Surowe transkrypty trzymaj prywatnie; cytuj tylko wycinki z kontekstem.

## Polityka transkryptów

- Domyślnie: transkrypty są prywatne (VAULT), nie w tym repo.
- Zobacz: `docs/TRANSCRIPTS_POLICY.pl.md`

## Artefakt: papier (ARCH-LEVELS)

Ścieżka: `papers/ARCH_LEVELS/`

- `main.tex` — adaptacja ARCH‑LEVELS / *Minds & Machines* (tło teoretyczne dla `docs/ARCH_LEVELS_MAPPING.md`).
