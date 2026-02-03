# Echo (open) — jak to wytłumaczyć ludziom bez ściemy (1 strona)

**Echo** to sposób na to, żeby długie projekty z LLM nie zależały od humorów platformy:
pamięci, resetów, zmian modeli, A/B testów i “dziwnych” zachowań.

## Problem
- Model raz “pamięta”, raz nie.
- Model raz odpowiada spójnie, raz robi drift.
- Platforma może się zmieniać bez ostrzeżenia.

## Rozwiązanie Echo
1) **Vault:** prawdą są artefakty (pliki), nie “wrażenie pamięci”.
2) **Log H_t:** każda interakcja jest rekordem (czas, wejście, wyjście, źródła).
3) **Poziom L_t:** rozmowa ma poziomy głębokości (od faktów do projektowania).
4) **F2 + histereza:** poziom rośnie/spada powoli, zależnie od jakości trajektorii (żeby nie “migało”).
5) **Hash/ledger:** kluczowe pliki i wyniki spinamy hashami (integralność).

## Co to NIE jest
- To nie jest “AI‑osoba”.
- To nie jest “magia pamięci”.
- To nie jest “obejście prawa”.

## Jak ktoś może pomóc (bez Twoich danych)
- implementacja schematu logu,
- narzędzia do hash/ledger,
- testy na syntetycznych danych,
- dokumentacja/UX.

**Minimalny rdzeń:** zobacz `ECHO_LITE_SPEC__v0.1`.
