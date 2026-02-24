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
- `prev` jest akceptowany jako krótki alias dla `prev_msg_sha256`.
- Jeśli nie chcesz hashować, możesz te pola pominąć.

## Opcjonalnie: tryb PAR (log user + asystent)

Jeśli chcesz **symetryczny** i bardziej audytowalny zapis, możesz logować **dwa rekordy na turę**:

- jeden rekord dla wiadomości użytkownika (`role: "user"`)
- jeden rekord dla odpowiedzi asystenta (`role: "assistant"`)

Zalecane konwencje (żeby nie psuć kompatybilności z narzędziami `H_t`):

- `t` ma być unikalne dla rekordu (czyli jedna tura PAR zużywa dwa `t`).
- Użyj `turn` (int) lub `turn_id` (string), żeby spiąć parę.
- W wersji privacy-first możesz pominąć `w_t` / `y_t` i oprzeć się o hashe + krótki, zredagowany `notes`.

Przykład:

```text
HT_APPEND {"t":12,"turn":6,"role":"user","timestamp":"2026-02-01T18:47:12Z","mode":"TECH","L_t":3,"algo":"ECHOHASH/v1","prev":"...","payload_sha256":"...","context_sha256":"...","msg_sha256":"...","notes":"msg usera (redacted)"}
HT_APPEND {"t":13,"turn":6,"role":"assistant","timestamp":"2026-02-01T18:47:20Z","mode":"TECH","L_t":3,"algo":"ECHOHASH/v1","prev":"...","payload_sha256":"...","context_sha256":"...","msg_sha256":"...","notes":"odpowiedź"}
```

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


## Poziomy (postęp audytu)

`L_t` jest wymagane. Zalecane: traktuj je jako widoczny dla użytkownika **poziom audytu** (numer postępu). Zobacz: tools/docs/AUDIT_LEVELS.pl.md.

Zobacz też (tło): poziomy SLSA, RFC 6962, Sigstore Rekor, NIST SP 800‑92.

## (Opcjonalnie) Walidacja później

Jeśli ktoś jednak chce to zwalidować później:

```bash
python3 tools/tools/echo_ht_validate.py Ht.jsonl --lmax 5 --profile autolog
python3 tools/tools/echo_ht_report.py    Ht.jsonl --lmax 5

# extra helpers
python3 tools/tools/echo_levels.py Ht.jsonl --lmax 5
python3 tools/tools/echo_levels.py --ref
python3 tools/tools/echo_recall.py Ht.jsonl --last 20
```

To jest opcjonalne i nie jest wymagane w trybie “bez terminala”.

Jeśli chcesz JSON Schema pasujący do minimalnego profilu AutoLog, zobacz:
`tools/spec/ECHO_LITE_Ht_SCHEMA__autolog_min__v0.1__2026-02-18.json`.


