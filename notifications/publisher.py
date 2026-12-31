"""Podmiot (Subject) wzorca Observer rozsyłający zdarzenia wydatków."""

from __future__ import annotations

from shared.interfaces import ExpenseObserver
from shared.models import ExpenseEvent


class ExpenseEventPublisher:
    """Zarzadza subskrybentami i powiadamia ich o kazdym ExpenseEvent."""

    def __init__(self) -> None:
        self._observers: list[ExpenseObserver] = []

    @property
    def observer_count(self) -> int:
        return len(self._observers)

    def attach(self, observer: ExpenseObserver) -> None:
        """Subskrybuje obserwatora (bez duplikowania tej samej instancji)."""
        if observer not in self._observers:
            self._observers.append(observer)

    def detach(self, observer: ExpenseObserver) -> None:
        """Usuwa obserwatora z listy subskrybentow (bez bledu, jesli nie byl zapisany)."""
        if observer in self._observers:
            self._observers.remove(observer)

    def notify(self, event: ExpenseEvent) -> None:
        """Powiadamia kopie biezacej listy subskrybentow."""
        for observer in list(self._observers):
            observer.update(event)
