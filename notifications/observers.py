"""Konkretni obserwatorzy zdarzen wydatkow (wzorzec Observer)."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

from shared.interfaces import ExpenseObserver
from shared.models import ExpenseEvent, ExpenseEventType, format_pln


@dataclass(frozen=True)
class NotificationMessage:
    """Pojedyncze powiadomienie dostarczone do skrzynki uzytkownika."""

    recipient_id: str
    event_type: ExpenseEventType
    expense_id: str
    text: str
    balance_grosze: int | None
    timestamp: str


class GroupNotificationObserver(ExpenseObserver):
    """Tworzy powiadomienia dla czlonkow grupy z opcjonalnym aktualnym bilansem."""

    def __init__(
        self,
        recipients_provider: Callable[[], list[str]],
        balance_provider: Callable[[], dict[str, int]] | None = None,
    ) -> None:
        self._recipients_provider = recipients_provider
        self._balance_provider = balance_provider
        self._inboxes: dict[str, list[NotificationMessage]] = {}

    def update(self, event: ExpenseEvent) -> None:
        balances = self._balance_provider() if self._balance_provider is not None else {}
        for user_id in self._recipients_provider():
            user_balance = balances.get(user_id)
            balance_info = (
                f" | Twoj aktualny bilans: {format_pln(user_balance)}"
                if user_balance is not None
                else ""
            )
            msg = NotificationMessage(
                recipient_id=user_id,
                event_type=event.event_type,
                expense_id=event.expense.expense_id,
                text=f"{event.message}{balance_info}",
                balance_grosze=user_balance,
                timestamp=event.timestamp,
            )
            self._inboxes.setdefault(user_id, []).append(msg)

    def get_notifications(self, user_id: str) -> list[NotificationMessage]:
        """Zwraca kopie listy powiadomien danego uczestnika."""
        return list(self._inboxes.get(user_id, []))

    def get_all_notifications(self) -> list[NotificationMessage]:
        """Zwraca wszystkie wyslane powiadomienia."""
        all_msgs: list[NotificationMessage] = []
        for msgs in self._inboxes.values():
            all_msgs.extend(msgs)
        return all_msgs


class AuditHistoryObserver(ExpenseObserver):
    """Zapisuje chronologiczny dziennik wszystkich zdarzen wydatkow."""

    def __init__(self) -> None:
        self._history: list[ExpenseEvent] = []

    def update(self, event: ExpenseEvent) -> None:
        self._history.append(event)

    def get_history(self, event_type: ExpenseEventType | None = None) -> list[ExpenseEvent]:
        """Zwraca historie zdarzen (opcjonalnie przefiltrowana po typie)."""
        if event_type is None:
            return list(self._history)
        return [evt for evt in self._history if evt.event_type == event_type]
