# Plan projektu: model predykcyjny raka piersi

Dane: **Breast Cancer Wisconsin (Diagnostic)**, Kaggle `uciml/breast-cancer-wisconsin-data`
Cel: na podstawie cech jąder komórkowych z biopsji przewidzieć, czy guz jest **złośliwy (M)** czy **łagodny (B)**.

Zasada pracy: każdy etap kończy się tym, że umiesz własnymi słowami powiedzieć **co zrobiłeś, dlaczego i co z tego wynika**. Po każdym etapie robisz commit na GitHubie.

---

## Struktura folderu

```
breast-cancer-prediction/
├── README.md              ← wizytówka projektu na GitHubie (piszesz na końcu, etap 9)
├── PLAN.md                ← ten plik
├── requirements.txt       ← lista bibliotek (etap 9)
├── .gitignore             ← czego NIE wysyłać na GitHuba (token, surowe dane)
├── data/
│   ├── raw/               ← dane pobrane z API, nietknięte
│   └── processed/         ← dane po czyszczeniu
├── src/                   ← skrypty .py, uruchamiane po kolei
│   ├── 01_pobranie_danych.py
│   ├── 02_czyszczenie.py
│   ├── 03_eda.py
│   ├── 04_modele.py
│   └── 05_ewaluacja.py
└── reports/
    └── figures/           ← zapisane wykresy (pokażesz je w README)
```

Pliki `.gitkeep` są tylko po to, żeby git zapamiętał puste foldery (git nie śledzi pustych folderów).

---

## Harmonogram

| Kiedy | Etapy | Związek z kolokwium |
|---|---|---|
| Tydzień 1 | 0, 1, 2, 3 | API, pandas, numpy |
| Tydzień 2 | 4 | seaborn, matplotlib, plotly |
| Po kolokwium | 5, 6, 7, 8, 9 | (nowe rzeczy: sklearn, ewaluacja, GitHub na czysto) |

---

## Etap 0: Przygotowanie (git + GitHub)
- [ ] `git init` w tym folderze, pierwszy commit
- [ ] załóż puste repo na GitHubie, połącz (`git remote add origin ...`), `git push`
- [ ] zrozum: czym jest commit, push, co robi `.gitignore`

**Pytanie kontrolne:** dlaczego `kaggle.json` jest w `.gitignore`?

## Etap 1: Zrozumienie problemu (bez kodu!)
- [ ] przeczytaj opis datasetu na Kaggle
- [ ] co to jest biopsja cienkoigłowa (FNA) i skąd biorą się te liczby (zdjęcie komórek → pomiary jąder)
- [ ] 10 cech podstawowych (radius, texture, perimeter, area, smoothness, compactness, concavity, concave points, symmetry, fractal dimension), każda w 3 wersjach: `_mean`, `_se`, `_worst`. Co oznacza każda wersja?
- [ ] który błąd jest gorszy: **FN** (chora osoba dostaje wynik „łagodny”) czy **FP** (fałszywy alarm)? Co to znaczy dla wyboru metryki?
- [ ] zapisz 3–5 zdań „Problem” — trafią potem do README

**Pytanie kontrolne:** dlaczego sama accuracy tu nie wystarczy?

## Etap 2: Pobranie danych przez API → `src/01_pobranie_danych.py`
*(powtórka do kolokwium: API)*
- [ ] załóż token API na Kaggle (Settings → API → Create New Token), plik `kaggle.json`
- [ ] pobierz dane biblioteką `requests` z uwierzytelnieniem (login + klucz), sprawdź `status_code`
- [ ] odpowiedź to plik ZIP → rozpakuj (`zipfile`) do `data/raw/`
- [ ] zrozum: co to endpoint, zapytanie GET, kod odpowiedzi 200/401/404, po co token

**Pytanie kontrolne:** co się stanie przy złym tokenie i jak to zobaczysz w kodzie?

## Etap 3: Pierwsze spojrzenie i czyszczenie → `src/02_czyszczenie.py`
*(powtórka: pandas, numpy)*
- [ ] `shape`, `head`, `info`, `describe`, `dtypes`
- [ ] braki (`isna().sum()`) i duplikaty — co znalazłeś i co z tym robisz?
- [ ] kolumny bez wartości informacyjnej (np. `id`, pusta `Unnamed: 32`) — dlaczego je usuwasz?
- [ ] `diagnosis`: M/B → 1/0
- [ ] rozkład klas: ile M, ile B? (procentowo)
- [ ] zapis do `data/processed/`

**Pytanie kontrolne:** dlaczego nie nadpisujesz pliku z `data/raw/`?

## Etap 4: Analiza eksploracyjna (EDA) → `src/03_eda.py`
*(powtórka: seaborn, matplotlib, plotly)*
- [ ] wykres liczności klas
- [ ] histogramy / KDE wybranych cech z podziałem na M i B — które cechy najlepiej rozdzielają klasy?
- [ ] boxploty — wartości odstające
- [ ] heatmapa korelacji — które cechy mówią prawie to samo (np. radius / perimeter / area)?
- [ ] pairplot dla 4–5 najciekawszych cech
- [ ] 1–2 interaktywne wykresy w plotly
- [ ] **przy każdym wykresie komentarz `#` z jednym zdaniem wniosku**; najlepsze wykresy zapisz do `reports/figures/` (`plt.savefig`, a dla plotly `fig.write_html`)

**Pytanie kontrolne:** co oznacza korelacja 0.99 między dwiema cechami i czy to problem dla modelu?

---
*(tu kolokwium)*
---

## Etap 5: Przygotowanie danych do modelu → początek `src/04_modele.py`
- [ ] X (cechy) i y (diagnoza)
- [ ] podział train/test **ze stratyfikacją** — co to znaczy i po co?
- [ ] wyciek danych (data leakage) — czego nie wolno robić przed podziałem?
- [ ] skalowanie cech: dlaczego regresja logistyczna i KNN go potrzebują, a drzewo nie (nowa rzecz — wejdziemy w nią tylko jeśli ją zrozumiesz)
- [ ] czy wyrzucasz silnie skorelowane cechy? Decyzja + uzasadnienie

## Etap 6: Modele
- [ ] **baseline**: model, który zawsze mówi „łagodny” — jaką ma accuracy i recall? (punkt odniesienia)
- [ ] regresja logistyczna (znasz z DataCore)
- [ ] drzewo decyzyjne / las losowy
- [ ] opcjonalnie KNN
- [ ] tabela porównawcza

## Etap 7: Ewaluacja → `src/05_ewaluacja.py`
- [ ] macierz pomyłek dla każdego modelu
- [ ] precision, recall, F1, ROC AUC — co znaczy każda w języku lekarza?
- [ ] wiele podziałów / walidacja krzyżowa (jak 100 podziałów w DataCore) — czy wynik jest stabilny?
- [ ] zmiana progu decyzji (domyślnie 0.5) tak, żeby zwiększyć recall dla M — ile kosztuje to fałszywych alarmów?
- [ ] które cechy są najważniejsze (współczynniki / feature importance) i czy zgadza się to z EDA?

## Etap 8: Wnioski i ograniczenia
- [ ] który model wybierasz i dlaczego (nie tylko „bo miał najwyższy wynik”)
- [ ] ograniczenia: tylko 569 pacjentek, jeden ośrodek, dane z lat 90., brak danych demograficznych
- [ ] uczciwie: to model edukacyjny, nie narzędzie diagnostyczne

## Etap 9: Wykończenie na GitHuba
- [ ] `README.md`: problem → dane → jak uruchomić → najważniejsze wykresy → wyniki (tabela) → wnioski → ograniczenia
- [ ] `requirements.txt`
- [ ] każdy skrypt uruchomiony od zera po kolei (01 → 05) bez błędów, z komentarzami wyjaśniającymi kod
- [ ] ostatni commit + push, sprawdzenie, jak repo wygląda w przeglądarce

---

## Dziennik decyzji
*(tu zapisuj krótko każdą ważniejszą decyzję i jej powód — przyda się do README i jak ktoś zapyta „dlaczego tak?”)*

-
