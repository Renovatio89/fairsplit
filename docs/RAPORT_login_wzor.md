# Zadanie 3. Mój wkład w projekt

<!-- Zmień nazwę pliku na RAPORT_<TwojLoginGitHub>.md i uzupełnij pola wyłącznie prawdziwymi danymi, commitami (pełne SHA) i linkami z GitHuba. Sprawdź dostęp do linków w trybie incognito przed oddaniem. -->

- Login GitHub — [login]
- Projekt i zespół — FairSplit, zespół [oznaczenie zespołu]
- Repozytorium — [https://github.com/organizacja/fairsplit]
- Oceniana wersja — [https://github.com/organizacja/fairsplit/commit/PELNY_SHA]
- Mój zakres — [jedno zdanie o własnym module: split / settlements / reports / notifications]

## A. Środowisko i reguły

### Narzędzie 1 — Google Antigravity / Gemini
[W 3–4 krótkich zdaniach podaj: nazwę i wersję/datę próby, sposób wczytania `AGENTS.md`, podział pracy między agentów (Agent A / Agent B), wynik sprawdzenia polecenia `python -m unittest discover -s tests/unit -v` oraz jedno ograniczenie i jak sobie z nim poradziłeś/aś.]

### Narzędzie 2 — Claude Code
[W 3–4 krótkich zdaniach podaj: nazwę i wersję (sprawdź czy >= 2.1.277 / odczyt przez `CLAUDE.md` z `@AGENTS.md`), datę próby, podział pracy między agentów, wynik sprawdzenia polecenia testowego oraz jedno ograniczenie i sposób obejścia.]

Moja reguła w AGENTS.md — [którą regułę dodałem/am lub zweryfikowałem/am] — [link do własnego commita lub komentarza w Issue]

## B. Funkcja i wzorzec

| Rezultat | Jedno zdanie o moim wkładzie | Link do commita |
|---|---|---|
| Funkcja | [co robi i kiedy wynik jest poprawny] | [URL] |
| Integracja | [jak współdziała przez `FairSplitService` / `shared/` i jak to sprawdzasz] | [URL] |
| Wzorzec | [nazwa wzorca, miejsce użycia i powód wyboru] | [URL] |

## C. Testy jednostkowe

| Przypadek | Dane i oczekiwany wynik w jednym zdaniu | Link do commita |
|---|---|---|
| Typowy | [dane i oczekiwany wynik] | [URL] |
| Graniczny lub błędny | [dane i oczekiwany wynik] | [URL] |

Uruchomienie i wynik — [`python -m unittest discover -s tests/unit -v`, faktyczna liczba testów i status, link do wpisu w PR]

## D. Dokumentacja

- Diagram UML — [`docs/uml/<modul>.puml` — co przedstawia i do jakiego kodu się odnosi] — [URL commita]
- Zmiana w specyfikacji — [`docs/specyfikacja.md` — ID wymagania i sprawdzalne kryterium akceptacji] — [URL commita]

## E. Gitflow i commity

- Moje zgłoszenie — [URL Issue]
- Moja gałąź i PR — [`feature/<nr>-<nazwa>` → `develop`] — [URL PR]
- Przykład atomowego commita — [jeden cel, który realizuje commit] — [URL commita]

## F. Systematyczność

<!-- Uwaga: tabela dopasowana do kryterium F z Zadanie_3.docx (4 tygodniowe okresy). Jeśli prowadzący wymaga wersji 3x2 tygodnie z oryginalnego wzoru RAPORT_login.md, scal odpowiednie wiersze. -->

| Okres | Data na GitHubie | Jeden konkretny rezultat | Link do PR, komentarza z commitem lub wyniku testów |
|---|---|---|---|
| Tydzień 1 | RRRR-MM-DD | [rezultat] | [URL] |
| Tydzień 2 | RRRR-MM-DD | [rezultat] | [URL] |
| Tydzień 3 | RRRR-MM-DD | [rezultat] | [URL] |
| Tydzień 4 | RRRR-MM-DD | [rezultat] | [URL] |

## G. Praca z AI i moja samoocena

- Przekazanie pracy — [co zrobił Agent A i co dokładnie otrzymał do niezależnego przeglądu Agent B]
- Moja decyzja — [uwaga z przeglądu Agenta B, moja decyzja i jej uzasadnienie] — [URL wpisu w PR]
- Moja weryfikacja — [konkretny test i faktyczny wynik po decyzji] — [URL commita lub wyniku testów]
- Moja samoocena — [co potrafię samodzielnie uzasadnić i co poprawię w kolejnym zadaniu]
