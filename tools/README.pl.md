# ECHO_LITE_TOOLS v0.1.3 (open)

Minimalne narzędzia do pracy w trybie **Echo‑Lite**:

- walidacja logu `H_t` (JSONL)
- raport operacyjny (F2/L_t/thrash + histereza)
- generator i weryfikacja `LEDGER__sha256.txt`
- prosta redakcja (maskowanie emaili/telefonów)
- **stack pack**: budowanie publicznego, zanonimizowanego wycinka rozmowy/dokumentu + kotwice hash (opcjonalnie)
- głosowanie commit‑reveal (transport‑agnostyczne, opcjonalne)

> Repo **nie zawiera** Twoich prywatnych dowodów (PDF/NDA/ZIP). Trzymasz je lokalnie w osobnym katalogu (vault),
> a do publicznego repo publikujesz tylko: kod + spec + syntetyczne przykłady + (opcjonalnie) hashe/kotwice.

## Dokumentacja
- Poziomy (public): `docs/LEVELS_PUBLIC.md`
- Jak publikować bez wycieku: `docs/PUBLISHING_GUIDE.md`
- Tryb bez terminala (AutoLog w czacie): `docs/AUTOLOG_IN_CHAT.pl.md`
- Algorytm “stackowania”: `docs/STACKING_ALGORITHM.md`
- Hashowanie/łańcuch (opcjonalnie): `docs/HASHING_METHOD.md`
- Spec (EN): `spec/ECHO_LITE_SPEC__v0.1__2026-01-29.md`
- Spec (PL): `spec/ECHO_LITE_SPEC__v0.1__2026-01-29.pl.md`

## Quickstart (10 minut)

```bash
python3 tools/echo_ht_validate.py examples/ECHO_Ht__seed__2026-01-31.jsonl --lmax 5
python3 tools/echo_ht_report.py    examples/ECHO_Ht__seed__2026-01-31.jsonl --lmax 5

python3 tools/echo_ledger.py make . --out ledger/LEDGER__sha256.txt
python3 tools/echo_ledger.py verify ledger/LEDGER__sha256.txt --root .
```

## Tryb bez terminala (tylko czat)

Jeśli nie chcesz uruchamiać komend, możesz używać Echo‑Lite tak, żeby log robił się „sam” w czacie:

- Wklej prompt startowy z `docs/AUTOLOG_IN_CHAT.pl.md` (albo `examples/autolog_prompt.txt`).
- Rozmawiaj normalnie; po każdej odpowiedzi asystenta powinna pojawić się linia `HT_APPEND {...}`.
- Napisz `EXPORT_HT`, żeby dostać gotowy JSONL do zapisania jako `Ht.jsonl`.

## Redakcja tekstu
```bash
python3 tools/redact.py input.txt > output.txt
```

## Stack pack (pokazujesz fragment bez ujawniania całości)
```bash
python3 tools/echo_stack.py make --in transcript.txt --out stacks --name demo_review --no-raw
```

## (Opcjonalnie) Hash‑chain logu H_t
```bash
python3 tools/echo_msg_hash.py chain --in examples/ECHO_Ht__seed__2026-01-31.jsonl --out /tmp/hashed.jsonl
```

## Licencja
MIT (zob. `LICENSE`).

---

English README: `README.md`
