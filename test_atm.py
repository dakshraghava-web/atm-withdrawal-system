"""Unit tests for the ATM Withdrawal System."""

import unittest
from atm_withdrawal import (
    DAILY_WITHDRAWAL_LIMIT,
    INITIAL_BALANCE,
    deposit_money,
    get_note_breakdown,
    withdraw_money,
)


class TestATMWithdrawalSystem(unittest.TestCase):
    def test_successful_withdrawal(self):
        balance, withdrawn, record = withdraw_money(INITIAL_BALANCE, "1800")
        self.assertEqual(record["status"], "SUCCESS")
        self.assertEqual(balance, INITIAL_BALANCE - 1800)
        self.assertEqual(withdrawn, 1800)
        self.assertEqual(record["notes"], {500: 3, 200: 1, 100: 1})

    def test_non_numeric_input_handled(self):
        balance, withdrawn, record = withdraw_money(INITIAL_BALANCE, "abc")
        self.assertEqual(record["status"], "FAILED")
        self.assertIn("valid numeric amount", record["message"])
        self.assertEqual(balance, INITIAL_BALANCE)
        self.assertEqual(withdrawn, 0.0)
        self.assertTrue(record["timestamp"])  # proves finally block executed

    def test_negative_amount_handled(self):
        balance, _, record = withdraw_money(INITIAL_BALANCE, "-500")
        self.assertEqual(record["status"], "FAILED")
        self.assertIn("greater than Rs. 0", record["message"])
        self.assertEqual(balance, INITIAL_BALANCE)

    def test_zero_amount_handled(self):
        balance, _, record = withdraw_money(INITIAL_BALANCE, "0")
        self.assertEqual(record["status"], "FAILED")
        self.assertIn("greater than Rs. 0", record["message"])
        self.assertEqual(balance, INITIAL_BALANCE)

    def test_non_multiple_of_100_handled(self):
        balance, _, record = withdraw_money(INITIAL_BALANCE, "250")
        self.assertEqual(record["status"], "FAILED")
        self.assertIn("multiple of Rs. 100", record["message"])
        self.assertEqual(balance, INITIAL_BALANCE)

    def test_insufficient_balance_handled(self):
        balance, _, record = withdraw_money(1000.0, "2000")
        self.assertEqual(record["status"], "FAILED")
        self.assertIn("Insufficient balance", record["message"])
        self.assertEqual(balance, 1000.0)

    def test_daily_limit_exceeded_handled(self):
        balance, withdrawn, record = withdraw_money(
            INITIAL_BALANCE, "3000", withdrawn_today=3000.0
        )
        self.assertEqual(record["status"], "FAILED")
        self.assertIn("Daily limit", record["message"])
        self.assertEqual(balance, INITIAL_BALANCE)
        self.assertEqual(withdrawn, 3000.0)

    def test_deposit_success_and_invalid(self):
        balance, record = deposit_money(5000.0, "1500")
        self.assertEqual(record["status"], "SUCCESS")
        self.assertEqual(balance, 6500.0)

        balance2, record2 = deposit_money(balance, "xyz")
        self.assertEqual(record2["status"], "FAILED")
        self.assertEqual(balance2, 6500.0)

    def test_note_breakdown(self):
        self.assertEqual(get_note_breakdown(1700), {500: 3, 200: 1})
        self.assertEqual(get_note_breakdown(300), {200: 1, 100: 1})


if __name__ == "__main__":
    unittest.main()
