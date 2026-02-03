# Echo — lista zadań (żeby inni mogli wejść bez Twoich danych)

## Zasada
Wkład ma być możliwy **bez dostępu do prywatnych rozmów**.

### A) Core (najważniejsze)
- [ ] CLI: wczytaj log H_t (JSON/CSV) → policz podstawowe metryki F2 (heurystyki).
- [ ] Implementacja histerezy: θ_up/θ_down + smooth (EMA lub średnia krocząca).
- [ ] Generator ledgera: SHA‑256 dla paczki + plik `LEDGER.txt`.

### B) UX (żeby ludzie to rozumieli)
- [ ] “Quickstart”: 10 minut do pierwszego logu.
- [ ] Template: `session.md` (cel, tryb, źródła, wynik).

### C) Safety & privacy
- [ ] Narzędzie do redakcji (maskowanie emaili, numerów, identyfikatorów).
- [ ] Checklisty: co wolno wrzucać publicznie (a czego nie).

### D) Testy
- [ ] Syntetyczne logi (scenariusze) do walidacji: drift, sprzeczności, thrash.
- [ ] Raport: liczba przełączeń L_t w scenariuszach.

## Licencja i zasady wkładu
- brak danych osobowych,
- brak doxxingu,
- brak treści, które robią krzywdę osobom trzecim.
