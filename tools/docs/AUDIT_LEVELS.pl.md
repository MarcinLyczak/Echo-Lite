## Poziomy (postęp audytu)

`L_t` jest wymagane w każdym rekordzie `H_t`.

Traktuj `L_t` jako **poziom procesu/dojrzałości** (nie „pewność”, nie „ocena prawdy”): powinien rosnąć, gdy wdrażasz silniejsze praktyki *audytowalności* logu, buildu lub workflow.

Schemat Echo‑Lite dopuszcza `L_t` w zakresie **0–15**. W praktyce wiele zastosowań używa mniejszej, „widocznej dla użytkownika” skali. Ten dokument proponuje pragmatyczną drabinkę **0–7**.

### Proponowana drabinka (0–7)

| Poziom | Co możesz uczciwie twierdzić | Typowe praktyki (przykłady) |
|---:|---|---|
| 0 | „Coś zanotowałem/am.” | Luźne notatki, brak stabilnych identyfikatorów. |
| 1 | „Istnieje ustrukturyzowany log.” | JSONL `H_t` z polami wymaganymi (`t`, `timestamp`, `mode`, `L_t`). Higiena: monotoniczne `t`, ISO‑timestamp, brak zgadywania. |
| 2 | „Da się odtworzyć kontekst.” | Dodaj minimalne wskaźniki treści: krótki zredagowany `notes` albo `w_t`/`y_t`, gdy to bezpieczne. Od czasu do czasu uruchom `echo_ht_validate`. |
| 3 | „Łańcuch jest odporny na ciche podmiany.” | Dodaj opcjonalne pola EchoHash v1 (`payload_sha256`, `context_sha256`, `msg_sha256`, `prev`). Weryfikuj narzędziami przed udostępnianiem. |
| 4 | „Jest podpisany snapshot.” | Okresowe podpisywanie snapshotów/ledgerów (offline key, rotacja, rozdział obowiązków). Podpis przechowuj obok artefaktu. |
| 5 | „Możliwa jest niezależna weryfikacja.” | Polityka retencji + przeglądy; publikacja hashy/ledgerów dla osób trzecich; praktyki zarządzania logami w stylu enterprise. |
| 6 | „Jest publiczna przejrzystość / świadek.” | Commit do append‑only transparency logu (np. Rekor) albo świadek w stylu CT, żeby inni mogli sprawdzić inclusion proofs. |
| 7 | „Dojrzałość zgodna z praktykami supply‑chain.” | Attestacje provenance, (gdzie możliwe) reproducible builds, praktyki zbliżone do SLSA dla build+release, oraz opisany incident response na wypadek awarii audytu. |

> Uwagi:
> - Poziomy są **inkrementalne**. Możesz mieszać praktyki; wybierz *najniższy* poziom, który jest stale prawdziwy.
> - Jeśli Twoje narzędzia domyślnie używają `--lmax 5`, ustaw `--lmax 7`, gdy wdrażasz pełną skalę 0–7.

### Referencje / inspiracje

- Poziomy SLSA: https://slsa.dev/spec/v1.0/levels
- RFC 6962 (Certificate Transparency): https://www.rfc-editor.org/rfc/rfc6962.html
- Sigstore Rekor (transparency log): https://docs.sigstore.dev/logging/overview/
- NIST SP 800‑92 (log management): https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-92.pdf
