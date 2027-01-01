"""Testy jednostkowe modulu notifications (Osoba 4 — Observer)."""

import unittest

from notifications import (
    AuditHistoryObserver,
    ExpenseEventPublisher,
    GroupNotificationObserver,
)
from shared import Expense, ExpenseEvent, ExpenseEventType


def _make_event(event_id: str, event_type: ExpenseEventType = ExpenseEventType.EXPENSE_ADDED) -> ExpenseEvent:
    exp = Expense(
        expense_id=event_id,
        description="Testowy rachunek",
        payer_id="pawel",
        amount_minor=10000,
        currency="PLN",
        amount_pln_grosze=10000,
        split_method="equal",
        participants=("ola", "pawel"),
        shares_grosze={"ola": 5000, "pawel": 5000},
    )
    return ExpenseEvent(
        event_type=event_type,
        expense=exp,
        actor_id="pawel",
        message="Dodano testowy rachunek",
    )


class TestNotificationsModule(unittest.TestCase):
    def test_attach_no_duplicates_and_detach_stops_delivery(self) -> None:
        publisher = ExpenseEventPublisher()
        audit = AuditHistoryObserver()

        publisher.attach(audit)
        publisher.attach(audit)
        self.assertEqual(publisher.observer_count, 1)

        publisher.notify(_make_event("e1"))
        self.assertEqual(len(audit.get_history()), 1)

        publisher.detach(audit)
        publisher.detach(audit)  # brak bledu przy ponownym detach
        publisher.notify(_make_event("e2"))
        self.assertEqual(len(audit.get_history()), 1)

    def test_group_notifications_include_balance_for_all_members(self) -> None:
        publisher = ExpenseEventPublisher()
        notifier = GroupNotificationObserver(
            recipients_provider=lambda: ["ola", "pawel"],
            balance_provider=lambda: {"ola": -5000, "pawel": 5000},
        )
        publisher.attach(notifier)
        publisher.notify(_make_event("e1"))

        ola_msgs = notifier.get_notifications("ola")
        pawel_msgs = notifier.get_notifications("pawel")
        self.assertEqual(len(ola_msgs), 1)
        self.assertEqual(len(pawel_msgs), 1)
        self.assertIn("-50,00 zł", ola_msgs[0].text)
        self.assertIn("50,00 zł", pawel_msgs[0].text)

    def test_audit_history_filters_by_event_type(self) -> None:
        publisher = ExpenseEventPublisher()
        audit = AuditHistoryObserver()
        publisher.attach(audit)

        publisher.notify(_make_event("e1", ExpenseEventType.EXPENSE_ADDED))
        publisher.notify(_make_event("e1", ExpenseEventType.EXPENSE_UNDONE))

        self.assertEqual(len(audit.get_history()), 2)
        self.assertEqual(len(audit.get_history(ExpenseEventType.EXPENSE_ADDED)), 1)
        self.assertEqual(len(audit.get_history(ExpenseEventType.EXPENSE_UNDONE)), 1)


if __name__ == "__main__":
    unittest.main()
