"""Hierarchia wyjatkow domenowych FairSplit."""


class FairSplitError(Exception):
    """Bazowy wyjatek aplikacji FairSplit."""


class ValidationError(FairSplitError):
    """Blad walidacji danych wejsciowych (kwoty, uczestnicy, parametry)."""


class UnsupportedCurrencyError(FairSplitError):
    """Nieobslugiwana waluta przy przeliczaniu."""


class UnsupportedFormatError(FairSplitError):
    """Nieobslugiwany format eksportu raportu."""


class EmptyCommandHistoryError(FairSplitError):
    """Proba cofniecia lub ponowienia operacji na pustym stosie."""


class IncompleteReportError(FairSplitError):
    """Proba zbudowania raportu bez wymaganych sekcji."""
