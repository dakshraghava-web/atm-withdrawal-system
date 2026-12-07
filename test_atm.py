"""Unit tests for the ATM Withdrawal System."""

import unittest

from atm import ATMSystem
from exceptions import (
    AccountLockedError,
    DailyLimitExceededError,
    InsufficientFundsError,
    InvalidAmountError,
    InvalidPinError,
)


class TestATMSystem(unittest.TestCase):
    def setUp(self) -> None:
        self.atm = ATMSystem(
            account_holder="Test User",
            pin="1234",
            initial_balance=5000.0,
            daily_limit=3000.0,
            max_pin_attempts=3,
        )

    def test_valid_pin(self) -> None:
        self.assertTrue(self.atm.verify_pin("1234"))
        self.assertEqual(self.atm.failed_attempts, 0)

    def test_invalid_pin_and_lockout(self) -> None:
        with self.assertRaises(InvalidPinError):
            self.atm.verify_pin("0000")
        with self.assertRaises(InvalidPinError):
            self.atm.verify_pin("1111")
        with self.assertRaises(AccountLockedError):
            self.atm.verify_pin("2222")
        self.assertTrue(self.atm.is_locked)

    def test_successful_withdrawal_updates_balance_and_logs(self) -> None:
        new_balance = self.atm.withdraw("1500")
        self.assertEqual(new_balance, 3500.0)
        self.assertEqual(self.atm.check_balance(), 3500.0)
        self.assertEqual(len(self.atm.transaction_log), 1)
        self.assertIn("SUCCESS", self.atm.transaction_log[0])

    def test_non_numeric_withdrawal_raises_and_logs(self) -> None:
        with self.assertRaises(InvalidAmountError):
            self.atm.withdraw("abc")
        self.assertEqual(len(self.atm.transaction_log), 1)
        self.assertIn("FAILED", self.atm.transaction_log[0])

    def test_negative_or_zero_withdrawal(self) -> None:
        with self.assertRaises(InvalidAmountError):
            self.atm.withdraw(0)
        with self.assertRaises(InvalidAmountError):
            self.atm.withdraw(-500)

    def test_non_multiple_of_100_withdrawal(self) -> None:
        with self.assertRaises(InvalidAmountError):
            self.atm.withdraw(250)

    def test_insufficient_funds(self) -> None:
        atm_low = ATMSystem("Low", "1234", initial_balance=500.0, daily_limit=3000.0)
        with self.assertRaises(InsufficientFundsError):
            atm_low.withdraw(1000)
        self.assertEqual(atm_low.check_balance(), 500.0)
        self.assertIn("FAILED", atm_low.transaction_log[0])

    def test_daily_limit_exceeded(self) -> None:
        self.atm.withdraw(2000)
        with self.assertRaises(DailyLimitExceededError):
            self.atm.withdraw(1500)
        self.assertEqual(self.atm.check_balance(), 3000.0)

    def test_deposit_success_and_invalid(self) -> None:
        self.assertEqual(self.atm.deposit("1000"), 6000.0)
        with self.assertRaises(InvalidAmountError):
            self.atm.deposit("-100")
        self.assertEqual(len(self.atm.transaction_log), 2)


if __name__ == "__main__":
    unittest.main()
