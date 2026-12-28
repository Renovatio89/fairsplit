"""Wspolne modele danych FairSplit. Kwoty sa zawsze liczbami calkowitymi (grosze/centy)."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Any


def format_pln(amount_grosze: int) -> str:
    """Formatuje kwote w groszach jako tekst PLN, np. -13800 -> '-138,00 zł'."""
    sign = "-" if amount_grosze < 0 else ""
    abs_val = abs(amount_grosze)
    zl, gr = divmod(abs_val, 100)
    return f"{sign}{zl},{gr:02d} zł"


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


class ExpenseEventType(str, Enum):
    """Typy zdarzen publikowanych po zmianie wydatku."""

    EXPENSE_ADDED = "EXPENSE_ADDED"
    EXPENSE_UPDATED = "EXPENSE_UPDATED"
    EXPENSE_UNDONE = "EXPENSE_UNDONE"
    EXPENSE_REDONE = "EXPENSE_REDONE"


@dataclass(frozen=True)
class User:
    """Uczestnik grupy rozliczeniowej."""

    user_id: str
    name: str

    def __post_init__(self) -> None:
        if not self.user_id.strip():
            raise ValueError("user_id nie moze byc puste")
        if not self.name.strip():
            raise ValueError("name nie moze byc puste")


@dataclass(frozen=True)
class Expense:
    """Wydatek zapisany w grupie.

    amount_minor: kwota oryginalna w najmniejszej jednostce waluty (grosze/centy).
    amount_pln_grosze: przeliczona kwota w groszach PLN.
    shares_grosze: wyliczony podzial kosztu (user_id -> grosze PLN).
    """

    expense_id: str
    description: str
    payer_id: str
    amount_minor: int
    currency: str
    amount_pln_grosze: int
    split_method: str
    participants: tuple[str, ...]
    shares_grosze: dict[str, int]
    split_params: dict[str, Any] = field(default_factory=dict)
    created_at: str = field(default_factory=_utc_now_iso)


@dataclass(frozen=True)
class Settlement:
    """Pojedynczy przelew rozliczeniowy w groszach PLN."""

    from_user_id: str
    to_user_id: str
    amount_grosze: int


@dataclass(frozen=True)
class ExpenseEvent:
    """Zdarzenie domenowe przekazywane obserwatorom."""

    event_type: ExpenseEventType
    expense: Expense
    actor_id: str
    message: str
    timestamp: str = field(default_factory=_utc_now_iso)


@dataclass(frozen=True)
class TripReport:
    """Zbudowane podsumowanie rozliczen grupy."""

    group_name: str
    title: str
    currency: str
    participants: dict[str, str]
    expenses: tuple[Expense, ...]
    balances_grosze: dict[str, int]
    settlements: tuple[Settlement, ...]
    total_pln_grosze: int
    generated_at: str = field(default_factory=_utc_now_iso)


@dataclass(frozen=True)
class ExportResult:
    """Wynik eksportu raportu do wybranego formatu pliku."""

    content: str
    filename: str
    mime_type: str
