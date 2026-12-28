"""Interfejsy (kontrakty) oddzielajace moduly FairSplit."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Protocol

from shared.models import ExpenseEvent, TripReport


class SplitStrategy(ABC):
    """Wzorzec Strategy: kontrakt dla strategii podzialu wydatku."""

    @property
    @abstractmethod
    def name(self) -> str:
        """Nazwa identyfikujaca strategie (np. 'equal', 'exact', 'percentage')."""

    @abstractmethod
    def calculate_shares(
        self,
        amount_grosze: int,
        participants: list[str],
        params: dict[str, Any] | None = None,
    ) -> dict[str, int]:
        """Zwraca slownik {user_id: kwota_w_groszach} sumujacy sie do amount_grosze."""


class CurrencyConverter(Protocol):
    """Wzorzec Adapter (Target): kontrakt przeliczania kwot na grosze PLN."""

    def convert_to_pln(self, amount_minor: int, currency: str) -> int:
        """Przelicza kwote w najmniejszej jednostce waluty obcej na grosze PLN."""
        ...


class Command(ABC):
    """Wzorzec Command: operacja z mozliwoscia wykonania i cofniecia."""

    @property
    @abstractmethod
    def description(self) -> str:
        """Czytelny opis operacji do historii."""

    @abstractmethod
    def execute(self) -> Any:
        """Wykonuje operacje."""

    @abstractmethod
    def undo(self) -> Any:
        """Cofa skutki operacji."""


class ReportExporter(ABC):
    """Wzorzec Factory Method (Product): eksporter raportu do konkretnego formatu."""

    @property
    @abstractmethod
    def file_extension(self) -> str:
        """Rozszerzenie pliku bez kropki (np. 'csv', 'json', 'txt')."""

    @property
    @abstractmethod
    def mime_type(self) -> str:
        """Naglowek Content-Type dla odpowiedzi HTTP."""

    @abstractmethod
    def export(self, report: TripReport) -> str:
        """Serializuje TripReport do ciagu tekstowego."""


class ExpenseObserver(ABC):
    """Wzorzec Observer: odbiorca zdarzen dotyczacych wydatkow grupy."""

    @abstractmethod
    def update(self, event: ExpenseEvent) -> None:
        """Reaguje na zdarzenie dotyczace wydatku."""
