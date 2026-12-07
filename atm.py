"""Core ATM Withdrawal System logic using try, except, and finally."""

from exceptions import (
    AccountLockedError,
    DailyLimitExceededError,
    InsufficientFundsError,
    InvalidAmountError,
    InvalidPinError,
)


class ATMSystem:
    """Simulates an ATM account with PIN verification and safe withdrawals."""

    def __init__(
        self,
        account_holder: str,
        pin: str,
        initial_balance: float = 10000.0,
        daily_limit: float = 5000.0,
        max_pin_attempts: int = 3,
    ) -> None:
        self.account_holder = account_holder
        self._pin = pin
        self.balance = float(initial_balance)
        self.daily_limit = float(daily_limit)
        self.withdrawn_today = 0.0
        self.max_pin_attempts = max_pin_attempts
        self.failed_attempts = 0
        self.is_locked = False
        self.transaction_log: list[str] = []

    def verify_pin(self, entered_pin: str) -> bool:
        """Verify the user's PIN, locking the account after max failed attempts."""
        if self.is_locked:
            raise AccountLockedError(
                "Account is locked due to multiple incorrect PIN attempts."
            )

        if entered_pin != self._pin:
            self.failed_attempts += 1
            remaining = self.max_pin_attempts - self.failed_attempts
            if remaining <= 0:
                self.is_locked = True
                raise AccountLockedError(
                    "Too many incorrect PIN attempts. Your account is now locked."
                )
            raise InvalidPinError(
                f"Incorrect PIN. {remaining} attempt(s) remaining."
            )

        self.failed_attempts = 0
        return True

    def check_balance(self) -> float:
        """Return the current account balance."""
        return self.balance

    def withdraw(self, raw_amount: str | float | int) -> float:
        """
        Process a cash withdrawal using try, except, and finally.

        Returns the updated balance if successful, or re-raises the error
        after logging the transaction attempt in the finally block.
        """
        status = "FAILED"
        amount = 0.0

        try:
            try:
                amount = float(raw_amount)
            except (TypeError, ValueError) as exc:
                raise InvalidAmountError(
                    "Invalid input. Please enter a numeric amount."
                ) from exc

            if amount <= 0:
                raise InvalidAmountError(
                    "Withdrawal amount must be greater than zero."
                )

            if amount % 100 != 0:
                raise InvalidAmountError(
                    "Amount must be in multiples of 100 (e.g., 100, 500, 1000)."
                )

            if amount > self.balance:
                raise InsufficientFundsError(
                    f"Insufficient funds. Available balance: {self.balance:.2f}"
                )

            remaining_limit = self.daily_limit - self.withdrawn_today
            if amount > remaining_limit:
                raise DailyLimitExceededError(
                    f"Daily withdrawal limit exceeded. Remaining limit: {remaining_limit:.2f}"
                )

            self.balance -= amount
            self.withdrawn_today += amount
            status = "SUCCESS"
            return self.balance

        except (
            InvalidAmountError,
            InsufficientFundsError,
            DailyLimitExceededError,
        ):
            raise

        finally:
            self.transaction_log.append(
                f"WITHDRAW | Amount: {amount:.2f} | Status: {status} | Balance: {self.balance:.2f}"
            )

    def deposit(self, raw_amount: str | float | int) -> float:
        """Process a cash deposit using try, except, and finally."""
        status = "FAILED"
        amount = 0.0

        try:
            try:
                amount = float(raw_amount)
            except (TypeError, ValueError) as exc:
                raise InvalidAmountError(
                    "Invalid input. Please enter a numeric amount."
                ) from exc

            if amount <= 0:
                raise InvalidAmountError(
                    "Deposit amount must be greater than zero."
                )

            self.balance += amount
            status = "SUCCESS"
            return self.balance

        except InvalidAmountError:
            raise

        finally:
            self.transaction_log.append(
                f"DEPOSIT  | Amount: {amount:.2f} | Status: {status} | Balance: {self.balance:.2f}"
            )
