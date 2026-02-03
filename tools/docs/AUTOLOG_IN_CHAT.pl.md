# Tryb bez terminala: AutoLog w czacie

Echo‑Lite można używać **bez żadnych komend**.

Idea: w trakcie rozmowy asystent dopisuje po każdej odpowiedzi **jedną linijkę logu** w formacie czytelnym dla maszyny. Potem możesz skopiować te linie do pliku `Ht.jsonl` (JSONL).

To jest tryb dla osób, którym nie chce się odpalać terminala ani “klepać komend” w trakcie sesji.

## Jak to działa

- Po każdej odpowiedzi asystenta dopisz dokładnie **jedną** linię zaczynającą się od:

  `HT_APPEND `

  a dalej **zminimalizowany obiekt JSON**.

- Obiekt JSON powinien być rekordem `H_t` (albo minimalnym podzbiorem) i musi:
  - nie zgadywać
  - jeśli czegoś nie wiesz, wpisz `"UNKNOWN"` albo pomiń pole
  - nie powielać wrażliwej treści (lepiej hashe / zanonimizowane podglądy)

- Gdy użytkownik napisze `EXPORT_HT`, asystent ma wypisać wszystkie obiekty `HT_APPEND` jako czysty JSONL (bez komentarzy).

## Minimalny rekord (polecany)

```json
{
  "t": 12,
  "timestamp": "2026-02-01T18:47:12Z",
  "mode": "TECH",
  "L_t": 3,
  "algo": "ECHOHASH/v1",
  "prev": "000000...",
  "payload_sha256": "...",
  "context_sha256": "...",
  "msg_sha256": "...",
  "notes": "opcjonalnie"
}
```

- `payload_sha256`, `context_sha256`, `msg_sha256` opisuje `docs/HASHING_METHOD.md`.
- Jeśli nie chcesz hashować, możesz te pola pominąć.

## Gotowy prompt do wklejenia

Wklej na początku rozmowy:

> **AUTOLOG MODE (Echo‑Lite)**
> 
> Po każdej odpowiedzi asystenta dopisz dokładnie jedną linię zaczynającą się od `HT_APPEND `, a dalej pojedynczy zminimalizowany obiekt JSON.
> - **Nie** zgaduj brakujących faktów.
> - Jeśli coś jest nieznane, wpisz `"UNKNOWN"` albo pomiń pole.
> - Nie powielaj prywatnej treści; preferuj hashe i krótkie zanonimizowane podglądy.
> 
> Gdy napiszę `EXPORT_HT`, wypisz wyłącznie JSONL (każdy obiekt w osobnej linii) i nic więcej.

## (Opcjonalnie) Walidacja później

Jeśli ktoś jednak chce to zwalidować później:

```bash
python3 tools/echo_ht_validate.py Ht.jsonl --lmax 5
python3 tools/echo_ht_report.py    Ht.jsonl --lmax 5
```

To jest opcjonalne i nie jest wymagane w trybie “bez terminala”.
