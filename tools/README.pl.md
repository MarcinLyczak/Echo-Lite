# ECHO_LITE_TOOLS v0.1.5

Minimalne narzędzia CLI do pracy w trybie **Echo‑Lite** (public‑safe, bez zewnętrznych zależności).

- walidacja logu `H_t` (JSONL)
- raport operacyjny (`F2` / `L_t` / thrash + proste heurystyki histerezy)
  - opcjonalnie: `--apply` (wpisuje sugerowane `L_t` do nowego pliku)
- opcjonalnie: wyliczenie sugerowanej serii `F2`
- symulator histerezy (toy)
- generator i weryfikacja `LEDGER__sha256.txt`
- prosta redakcja (maskowanie emaili/telefonów)
- **stack pack**: publiczny, zanonimizowany wycinek + kotwice hash (opcjonalne)
- głosowanie commit‑reveal (transport‑agnostyczne, opcjonalne)
- `echo_sync` (weryfikacja WORK + snapshot kanonu)

> To repo ma być **publiczne**. Nie ma tu Twoich prywatnych dowodów (PDF/NDA/eksporty/ID).
> Prywatne materiały trzymasz w osobnym vault, a publicznie publikujesz tylko kod + spec + przykłady syntetyczne
> + (opcjonalnie) hashe/kotwice.

## Dokumentacja
- Poziomy (public): `docs/LEVELS_PUBLIC.md`
- Jak publikować bez wycieku: `docs/PUBLISHING_GUIDE.md`
- Tryb bez terminala (AutoLog w czacie): `docs/AUTOLOG_IN_CHAT.pl.md`
- Algorytm “stackowania”: `docs/STACKING_ALGORITHM.md`
- Hashowanie/łańcuch (opcjonalnie): `docs/HASHING_METHOD.md`
- `echo_sync`: `docs/ECHO_SYNC.md`
- Spec (EN): `spec/ECHO_LITE_SPEC__v0.1__2026-01-29.md`
- Spec (PL): `spec/ECHO_LITE_SPEC__v0.1__2026-01-29.pl.md`

## Quickstart (z roota repo)

```bash
# walidacja + raport przykładowego logu H_t
python3 tools/tools/echo_ht_validate.py tools/examples/ECHO_Ht__seed__2026-01-31.jsonl --lmax 5
python3 tools/tools/echo_ht_report.py   tools/examples/ECHO_Ht__seed__2026-01-31.jsonl --lmax 5

# opcjonalnie: sugerowane F2
python3 tools/tools/echo_compute_f2.py  tools/examples/ECHO_Ht__seed__2026-01-31.jsonl --window 10 --json

# opcjonalnie: symulator histerezy
python3 tools/tools/echo_hysteresis_sim.py --signal convergent --steps 20 --plot
```

## Tryb bez terminala (tylko czat)

Jeśli nie chcesz uruchamiać komend, możesz używać Echo‑Lite tak, żeby log robił się „sam” w czacie:

- Wklej prompt startowy z `docs/AUTOLOG_IN_CHAT.pl.md` (albo `examples/autolog_prompt.txt`).
- Rozmawiaj normalnie; po każdej odpowiedzi asystenta powinna pojawić się linia `HT_APPEND {...}`.
- Napisz `EXPORT_HT`, żeby dostać gotowy JSONL do zapisania jako `Ht.jsonl`.

## Redakcja tekstu

```bash
python3 tools/tools/redact.py input.txt > output.txt
```

## Stack pack (pokazujesz fragment bez ujawniania całości)

```bash
python3 tools/tools/echo_stack.py make --in transcript.txt --out stacks --name demo_review --no-raw
```

## (Opcjonalnie) Hash‑chain logu H_t

```bash
python3 tools/tools/echo_msg_hash.py chain --in tools/examples/ECHO_Ht__seed__2026-01-31.jsonl --out /tmp/hashed.jsonl
```

## (Opcjonalnie) Ledger dla katalogu

```bash
python3 tools/tools/echo_ledger.py make . --out /tmp/LEDGER__sha256.txt
python3 tools/tools/echo_ledger.py verify /tmp/LEDGER__sha256.txt --root .
```

## Licencja
MIT (zob. `LICENSE`).

---

English README: `README.md`
