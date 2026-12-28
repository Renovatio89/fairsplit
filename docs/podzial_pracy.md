# Podział pracy i harmonogram FairSplit

| Osoba | Login | Moduł | Wzorzec | Gałąź |
|---|---|---|---|---|
| Paweł | @Renovatio89 | `split/`, integracja `fairsplit/` | Strategy, Facade | `feature/<nr>-podzial-wydatkow`, `feature/<nr>-integracja-web` |
| Michał | @mischief-m | `settlements/` | Adapter, Command | `feature/<nr>-rozliczenia-waluty` |
| Ola | @czolaa | `reports/` | Builder, Factory Method | `feature/<nr>-raporty-eksport` |
| Vini | @ViNivvv1234 | `notifications/` | Observer | `feature/<nr>-powiadomienia-historia` |

`<nr>` to numer własnego Issue. Każdy zakłada swoje Issue sam i przypisuje je sobie.

| Okres | Rezultat każdej osoby |
|---|---|
| Tydzień 1 (28.12–3.01) | Issue z kryterium akceptacji, próba narzędzia AI opisana w komentarzu |
| Tydzień 2 (4–10.01) | Kod i testy modułu na własnej gałęzi, otwarty PR do `develop` |
| Tydzień 3 (11–17.01) | Przegląd z Agentem B, decyzja, reguła w `AGENTS.md`, UML i specyfikacja, scalony PR |
| Tydzień 4 (18–24.01) | Drugie Issue: naprawa błędu z testem i osobnym PR; integracja webowa |
| Rezerwa (25–29.01) | `release/1.0.0`, tag `v1.0.0`, raporty indywidualne |
