# Notatka projektowa: meta‑operator coupling

Ta notatka opisuje **źródłowe idee** stojące za Echo‑Lite oraz to, co jest „znanym budulcem”, a co jest **Twoją syntezą/workflow**.

> **Meta‑operator coupling**: celem jest mierzenie i (w ograniczonym sensie) sterowanie sprzężeniem pomiędzy modelem a człowiekiem.
> Koncepcja wywodzi się z intuicji pętli sprzężenia zwrotnego: człowiek ↔ model ↔ artefakty.
> W repo jest to implementowane jako **praktyczny placeholder**: proste wskaźniki + minimalne narzędzia, które pozwalają odtworzyć przebieg pracy.

## Co było “naszym pomysłem roboczym” (w sensie projektu, nie kryptografii)

1) **Sprzężenie przez artefakty**  
   Zamiast polegać na “pamięci” modelu, sprzężenie realizuje się przez:
   - publiczny, samoweryfikujący *pack* (spec + ledger SHA‑256 + fingerprint),
   - prywatny vault z oryginałami (poza repo),
   - jawne „linkowanie” publiczne↔prywatne przez hashe ciphertextu / manifesty.

2) **„Wykrywanie instancji” przez fingerprint**  
   Fingerprint paczki publicznej (hash ledgeru) działa jak identyfikator wersji: pozwala szybko ustalić,
   *na jakiej instancji / wydaniu* pracujesz i czy ktoś nie podmienił plików.

3) **Hash‑chain dla logów H_t (tamper‑evidence)**  
   Log w JSONL jest wzmacniany przez hashe (np. `msg_sha256`), żeby minimalnym kosztem dać ślad manipulacji.
   To jest klasyczna technika “tamper‑evident log”.

4) **Poziomy / progres (L_t)**  
   `L_t` jest liczbą, która ma sens użytkownikowi: “jak bardzo dojrzały jest mój proces audytu / dowodów”.
   To nie jest formalna certyfikacja, tylko praktyczny wskaźnik postępu.

## Co jest “znanym budulcem” (prior art)

Echo‑Lite **nie rości sobie praw do prymitywów kryptograficznych**:
- SHA‑256 i sumy kontrolne,
- łańcuchowanie hashy / logi odporne na manipulacje,
- podpisy commitów/tagów w Git,
- publiczne logi transparentności (np. Rekor) i timestamping (RFC 3161 / OpenTimestamps).

Nowość (jeśli w ogóle) jest w **złożeniu**: w tym jak te elementy są użyte jako workflow dla pracy człowiek–AI.

## Jak bezpiecznie opisywać wkład (żeby nie brzmiało jak „kradzież”)

Proponowana formuła (możesz wkleić do README / artykułu):

- **Wkład**: operacyjny protokół i narzędzia minimalne do budowania publicznie weryfikowalnego śladu pracy człowiek–AI,
  z twardym podziałem publiczne/prywatne i możliwością odtwarzania/udowadniania kroków.
- **Inspiracje**: standardowe praktyki (hash‑ledger, signed tags, transparency logs, timestamping) użyte jako budulec.
- **Granice**: brak roszczeń do prymitywów (SHA‑256, Git, itp.); brak obietnicy formalnej bezpieczeństwa.

## Notka o współpracy z LLM

W repo można dodać sekcję „Acknowledgements”:

- część tekstów i fragmentów kodu powstawała iteracyjnie z pomocą modeli językowych (ChatGPT/LLM),
- ostateczna selekcja, integracja, decyzje projektowe oraz odpowiedzialność za publikację należą do autora repo.

To jest zwykle bezpieczniejsze niż wpisywanie modelu jako “współautora” w sensie prawnym/akademickim.

## Gdzie dalej

- Jeśli chcesz dołączyć **dowód autorstwa / dowód istnienia w czasie** (bez ujawniania treści): zobacz `docs/AUTHORSHIP_EVIDENCE.pl.md`.
- Jeśli chcesz prowadzić listę cudzych artefaktów/licencji: `THIRD_PARTY_NOTICES.pl.md`.
## Pseudonimy i kryptonimy (Robert Jordan)

W niektórych artefaktach (np. `_EchoTrajectory_Manifest_v1.0-1.pdf`) pojawia się linia:

- `Author: Robert Jordan (Q‑017)`

W tym projekcie to **kryptonim/pseudonim** (odniesienie literackie do postaci Roberta Jordana z powieści Ernesta Hemingwaya *Komu bije dzwon*).
Nie ma to oznaczać autorstwa osoby trzeciej ani afiliacji.

Jeśli publikujesz taki artefakt, warto dodać tę notę w `tools/docs/heritage/README.md`, żeby uniknąć nieporozumień.
