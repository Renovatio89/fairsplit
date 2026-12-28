# Specyfikacja wymagań — FairSplit

## 1. Cel i reprezentacja danych

FairSplit to aplikacja webowa do rozliczania wspólnych wydatków grupowych, wyliczania bilansów oraz upraszczania listy przelewów końcowych. Wszystkie kwoty pieniężne są przechowywane jako całkowite liczby w najmniejszej jednostce waluty (`int`, np. grosze PLN, centy EUR).

## 2. Kontrakt wspólny (`shared/`)

- `User(user_id, name)` — uczestnik grupy (niepuste pola).
- `Expense(...)` — wydatek z kwotą oryginalną `amount_minor`, walutą `currency`, przeliczoną kwotą `amount_pln_grosze`, metodą podziału i mapą udziałów `shares_grosze`.
- `Settlement(from_user_id, to_user_id, amount_grosze)` — pojedynczy przelew w groszach PLN.
- `ExpenseEvent(event_type, expense, actor_id, message, timestamp)` — zdarzenie publikowane po operacjach na wydatkach.
- Interfejsy: `SplitStrategy`, `CurrencyConverter`, `Command`, `ReportExporter`, `ExpenseObserver`.

## 3. Wymagania funkcjonalne i kryteria akceptacji

### Osoba 1 — `split/` (wzorzec `Strategy`)
- [Do uzupełnienia w PR dla Issue #1]

### Osoba 2 — `settlements/` (wzorce `Adapter`, `Command`)
- [Do uzupełnienia w PR dla Issue #2]

### Osoba 3 — `reports/` (wzorce `Builder`, `Factory Method`)
- [Do uzupełnienia w PR dla Issue #3]

### Osoba 4 — `notifications/` (wzorzec `Observer`)
- [Do uzupełnienia w PR dla Issue #4]
