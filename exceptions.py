"""Custom exceptions for the ATM Withdrawal System."""


class ATMError(Exception):
    """Base exception for all ATM-related errors."""


class InvalidPinError(ATMError):
    """Raised when the entered PIN does not match the account PIN."""


class AccountLockedError(ATMError):
    """Raised when the account is locked due to too many failed PIN attempts."""


class InvalidAmountError(ATMError):
    """Raised when a transaction amount is zero, negative, or not a valid multiple."""


class InsufficientFundsError(ATMError):
    """Raised when the withdrawal amount exceeds the available balance."""


class DailyLimitExceededError(ATMError):
    """Raised when a withdrawal exceeds the remaining daily withdrawal limit."""
