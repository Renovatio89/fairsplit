# Zasady pracy nad FairSplit

Aplikacja webowa do rozliczania wspólnych wydatków grupowych, liczenia bilansów i upraszczania końcowych przelewów. Te same reguły obowiązują wszystkich agentów AI (Claude Code, Antigravity / Gemini, Codex).

## Cel i granice modułów

- Specyfikacja wymagań: `docs/specyfikacja.md`. Diagramy UML: `docs/uml/`.
- Wspólne modele (`User`, `Expense`, `Settlement`, `ExpenseEvent`) i interfejsy (`Protocol`/`ABC`) znajdują się w `shared/`. Agentom nie wolno zmieniać `shared/` bez zgody człowieka i zespołu.
- Kwoty przechowujemy wyłącznie jako `int` w najmniejszej jednostce waluty (grosze / centy). Zabronione jest używanie `float` do arytmetyki pieniężnej.

| Katalog | Odpowiedzialność | Wzorzec projektowy | Granica modułu |
|---|---|---|---|
| `shared/` | Modele, wyjątki i interfejsy | — | Kontrakt tylko do odczytu bez zgody zespołu |
| `split/` | Podział wydatków i zaokrąglenia | `Strategy` | Zwraca udziały `dict[str, int]` sumujące się do kwoty wydatku |
| `settlements/` | Przeliczanie walut, bilanse, przelewy, undo/redo | `Adapter`, `Command` | Przelicza waluty przez adapter; cofa/ponawia operacje przez komendy |
| `reports/` | Składanie raportu i eksport plików | `Builder`, `Factory Method` | Buduje `TripReport` i eksportuje CSV/JSON/TXT bez zmiany stanu grupy |
| `notifications/` | Powiadomienia grupy i historia zmian | `Observer` | Reaguje na `ExpenseEvent`, przechowuje skrzynkę powiadomień i dziennik |
| `fairsplit/` | Fasada serwisowa i serwer WWW + UI | Facade | Integruje moduły i udostępnia REST API + panel webowy |

## Przed edycją

1. Przeczytaj zgłoszenie GitHub Issue i powiązane wymaganie w `docs/specyfikacja.md`.
2. Sprawdź `git status --short --branch` i zachowaj cudze zmiany.
3. Przedstaw krótki plan, listę plików do edycji i jeden konkretny przykład oczekiwanego wyniku. Jeśli zmiana wymaga nowej zależności lub edycji `shared/`, zatrzymaj się i poproś człowieka o decyzję.

## Praca wieloagentowa (Gemini / Antigravity + Claude Code)

- **Agent A (implementacja i testy):** Pracuje wyłącznie w granicach przypisanego modułu i katalogu testów. Przy pracy TDD najpierw tworzy testy jednostkowe z kontraktu w `shared/` i kryterium akceptacji, a potem kod logiki z uzgodnionym wzorcem.
- **Agent B (niezależny przegląd):** Działa w osobnym kontekście (subagent albo osobna sesja/narzędzie). Dostaje wymaganie i diff względem `develop`. Bez edycji plików szuka błędów, przypadków brzegowych, naruszeń wzorca, zmian poza modułem oraz rozbieżności z dokumentacją.
- **Decyzja człowieka:** Student przyjmuje, poprawia lub odrzuca uwagi Agenta B, samodzielnie uruchamia testy i opisuje decyzję w PR. Agent nie wykonuje `git push`, nie scala PR i nie tworzy tagów bez polecenia człowieka.
- Przy równoległej edycji przydziel agentom rozłączne pliki lub osobne katalogi `git worktree`.

## Uruchamianie i weryfikacja

Projekt działa na samym Pythonie 3.12+ (biblioteka standardowa, bez obowiązkowych paczek z sieci). Wykonuj polecenia w katalogu głównym repozytorium:

- Start aplikacji webowej: `python -m fairsplit` (adres `http://127.0.0.1:8000`)
- Testy jednostkowe: `python -m unittest discover -s tests/unit -v`
- Testy integracyjne: `python -m unittest discover -s tests/integration -v`
- Opcjonalny lint/format (jeśli zainstalowane): `ruff check .` oraz `ruff format --check .`

Dla każdej zmiany zachowania dodaj test typowy oraz test graniczny lub błędnych danych. Nie osłabiaj asercji, aby wymusić przejście testu. W podsumowaniu oddziel testy faktycznie uruchomione od proponowanych i podaj dokładne wyniki.

## Gitflow, commity i gotowość zadania

- Gałęzie: `feature/<nr>-<krotka-nazwa>` z aktualnego `develop` (PR do `develop` z linkiem do Issue). Wydanie na `release/1.0.0` → scal do `main` z tagiem `v1.0.0` i przenieś poprawki do `develop`. Pilne poprawki po wydaniu: `hotfix/*` z `main`.
- Jeden commit = jeden sprawdzalny cel (np. `feat(split): dodaj podzial procentowy metoda najwiekszych reszt (#1)`). Oddziel refaktoring i masowe formatowanie od funkcji.
- Scalaj własny PR wyłącznie przez `Create a merge commit` (bez `squash` i bez `rebase`).
- Przed zakończeniem zaktualizuj `docs/specyfikacja.md` i odpowiedni diagram `docs/uml/*.puml` (zgodność nazw klas i metod z kodem). Nie umieszczaj kluczy API, tokenów ani pełnych rozmów z AI w repozytorium.
