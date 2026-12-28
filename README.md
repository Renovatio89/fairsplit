# FairSplit

Aplikacja webowa do rozliczania wspólnych wydatków grupowych, liczenia bilansów i upraszczania końcowych przelewów.

## Architektura i podział zespołu

Projekt wykorzystuje **Python 3.12+** i bibliotekę standardową (zero obowiązkowych zależności uruchomieniowych), dzięki czemu aplikacja i wszystkie testy działają od razu po sklonowaniu repozytorium.

| Osoba | Katalog | Odpowiedzialność | Wzorce projektowe |
|---|---|---|---|
| Wspólny kontrakt | `shared/` | Modele (`User`, `Expense`, `Settlement`, `ExpenseEvent`), wyjątki i interfejsy | — |
| Paweł (@Renovatio89) | `split/` | Podział wydatków (po równo, dokładne kwoty, procentowo) | `Strategy` |
| Michał (@mischief-m) | `settlements/` | Przeliczanie walut, bilans, minimalizacja przelewów, undo/redo | `Adapter`, `Command` |
| Ola (@czolaa) | `reports/` | Budowanie raportu i eksport do CSV, JSON, TXT | `Builder`, `Factory Method` |
| Vini (@ViNivvv1234) | `notifications/` | Powiadomienia dla uczestników grupy i historia zmian | `Observer` |
| Paweł — integracja | `fairsplit/` | Fasada `FairSplitService`, REST API i interfejs webowy (scenariusz „Ahoj Bar”) | `Facade` |

## Jak uruchomić aplikację i testy

Wymagany Python **3.12 lub nowszy** (testowane na Python 3.12+; kompatybilne z 3.13–3.15).

### Opcjonalne środowisko wirtualne

```bash
python -m venv .venv
# Linux/macOS:
source .venv/bin/activate
# Windows PowerShell:
.venv\Scripts\Activate.ps1
```

### Start aplikacji webowej

```bash
python -m fairsplit
```

Otwórz w przeglądarce: `http://127.0.0.1:8000` (port można zmienić zmienną `FAIRSPLIT_PORT`, np. `FAIRSPLIT_PORT=8080 python -m fairsplit`). Aplikacja startuje z gotowym scenariuszem demonstracyjnym **„Wyjście do Ahoj Bar”** (Wiktoria, Ola, Paweł, Michał).

### Uruchomienie testów

```bash
# Testy jednostkowe wszystkich 4 modułów
python -m unittest discover -s tests/unit -v

# Testy integracyjne (scenariusz Ahoj Bar + REST API)
python -m unittest discover -s tests/integration -v
```

Opcjonalne narzędzia deweloperskie (`pyproject.toml`, bez wpływu na działanie aplikacji):

```bash
pip install -e ".[dev]"
pytest -v
ruff check .
```

## Praca z agentami AI (Gemini / Antigravity + Claude Code)

- **Wspólne reguły:** `AGENTS.md` w katalogu głównym (pojedyncze źródło prawdy).
- **Claude Code:** plik `CLAUDE.md` zawiera wyłącznie `@AGENTS.md` (gwarantuje odczyt zasad także w starszych wersjach, w CI i przy obecności `CLAUDE.local.md`; od wersji 2.1.277 z 18.09.2026 Claude Code odczytuje `AGENTS.md` automatycznie, gdy nie istnieje `CLAUDE.md`).
- **Gemini / Antigravity:** Antigravity automatycznie ładuje `AGENTS.md` z katalogu głównego jako regułę `always_on` (bez frontmattera). Nie tworzymy osobnego `GEMINI.md`, aby nie dublować tokenów.

## Gitflow i dokumentacja

- Główna gałąź wydań: `main` (tag `v1.0.0`), integracyjna: `develop`, zadania: `feature/<nr>-<nazwa>`.
- Scalanie PR: wyłącznie `Create a merge commit` (bez `squash` i `rebase`).
- Podział pracy i harmonogram: `docs/podzial_pracy.md`.
- Specyfikacja wymagań: `docs/specyfikacja.md`.
- Diagramy UML (PlantUML): `docs/uml/`.
- Szablon raportu (4 okresy tygodniowe): `docs/RAPORT_login_wzor.md`.
