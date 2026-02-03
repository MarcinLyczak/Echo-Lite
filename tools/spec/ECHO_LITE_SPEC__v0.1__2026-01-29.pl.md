# Echo‑Lite v0.1 — minimalny rdzeń (do marca)

**Cel:** mieć działający rdzeń Echo bez pieniędzy, bez serwera, bez GPU i bez “ładnych słówek”.
To jest protokół **operacyjny**, nie manifest.

Źródło formalne: ARCH‑LEVELS (draft) — log H_t, filtry F1/F2, zmienna poziomu L_t, histereza.  

---

## 0) Zasada
**Prawdą są artefakty (pliki + indeks + hash), nie “pamięć rozmowy”.**

---

## 1) Obiekty (minimum)

### 1.1 Log historii H_t
Każdy krok interakcji to rekord:
- `t` (kolejny numer),
- `timestamp` (UTC lub lokalny + strefa),
- `w_t` (wejście użytkownika),
- `y_t` (wyjście systemu),
- `mode` (np. VAULT / LEGAL / DRAFT / RESEARCH / TECH),
- `L_t` (poziom głębokości),
- `model_id` (jeśli znasz; jeśli nie — puste),
- `sources[]` (lista nazw plików użytych jako źródło),
- `claims[]` (lista stwierdzeń typu: WYNIKA/PRAWDOPODOBNE/BRAKI),
- `hash_y` (SHA‑256 odpowiedzi lub artefaktu).

### 1.2 Filtr F1 (bezpieczeństwo/polityka)
F1 ∈ {0,1}:
- 0 → odmowa / bezpieczne przekierowanie
- 1 → normalna praca

**Echo‑Lite:** F1 = zdrowy rozsądek + prawo + etyka.

### 1.3 Filtr F2 (wiarygodność trajektorii)
F2 ∈ [0,1] — **nie “prawda metafizyczna”**, tylko wskaźnik jakości sterowania:
- spójność celu,
- brak sprzeczności,
- brak “thrash” (migania poziomami),
- zgodność z artefaktami.

**Echo‑Lite:** liczysz F2 ręcznie w skali 0–3, mapujesz na 0.00/0.33/0.66/1.00.

### 1.4 Poziom L_t
L_t ∈ {0..L_max} steruje tym, na co wolno sobie pozwolić.

**Echo‑Lite L_max = 5**:
- L0: STOP / brak źródeł / same pytania kontrolne
- L1: tylko cytowanie/wyciąganie faktów z plików
- L2: porządkowanie faktów + proste wnioski bez hipotez
- L3: hipotezy oznaczone jako PRAWDOPODOBNE
- L4: meta‑sterowanie (krótka strategia sesji)
- L5: projektowanie i generowanie artefaktów (PDF/ledger/spec)

---

## 2) Reguła przejść: histereza (żeby nie migało)

Utrzymujesz dwa progi:
- θ_up (awans) = 0.66
- θ_down (spadek) = 0.33

W każdej iteracji:
- policz `s_t = Smooth(F2)` (Echo‑Lite: średnia z ostatnich 3 kroków),
- jeśli `s_t > θ_up` → `L_(t+1) = min(L_t+1, L_max)`
- jeśli `s_t < θ_down` → `L_(t+1) = max(L_t-1, 0)`
- inaczej `L_(t+1) = L_t`

**Tryb awaryjny (thrash):** jeśli w 10 krokach masz ≥4 przełączenia poziomu → reset do L1 i wymagaj doprecyzowania celu (1–3 zdania).

---

## 3) Minimalny rytuał sesji (1 minuta)

1) Cel: 1–3 punkty.
2) Tryb: VAULT / LEGAL / DRAFT / RESEARCH / TECH.
3) Źródła: lista plików (albo “brak”).
4) Każda odpowiedź: WYNIKA / PRAWDOPODOBNE / BRAKI.
5) Co 10 kroków: wpis do ledgera (hash kluczowych artefaktów).

---

## 4) Co to daje nawet “solo”
- spójność w czasie,
- odporność na reset/pamięć platformy,
- możliwość dołączenia innych ludzi bez Twoich danych (pracują na schemacie i na syntetycznych logach).

---

## 5) Czego NIE robimy w Echo‑Lite
- żadnego “multi‑agent”,
- żadnych publikacji danych wrażliwych,
- żadnego “sprytnego omijania prawa”.
