# ATM Withdrawal System (Python)

A console-based **ATM Withdrawal System** built in Python to demonstrate **Exception Handling** using `try`, `except`, and `finally`.

> **Category:** Exception Handling-based Projects  
> **Core Concepts Used:** `try`, `except`, `finally` (plus custom exception classes for clear validation)

---

## Features

- **PIN Authentication:** 4-digit PIN verification (`1234` by default) with a 3-attempt limit.
- **Cash Withdrawal:** Validates numeric input, positive values, multiples of Rs. 100, daily withdrawal limits (Rs. 5,000), and available balance (starts at Rs. 10,000).
- **Currency Note Breakdown:** Automatically calculates optimal Rs. 500, Rs. 200, and Rs. 100 notes dispensed.
- **Cash Deposit & Balance Check:** Safely deposit funds and check remaining balance and daily limit.
- **Transaction History & Receipts:** Every transaction (whether successful or failed) is logged inside a `finally` block.
- **Zero External Dependencies:** Runs on standard Python 3.

---

## How `try`, `except`, and `finally` Are Used

| Block | Role in This Project |
| :--- | :--- |
| **`try`** | Attempts to convert user input to a number, check business rules (positive amount, multiple of 100, daily limit, sufficient balance), and deduct the amount. |
| **`except`** | Catches `ValueError` (e.g., typing `"abc"`), `InvalidAmountError`, `DailyLimitExceededError`, `InsufficientBalanceError`, and `KeyboardInterrupt` so the ATM never crashes. |
| **`finally`** | **Always executes** after every transaction (to record the timestamped audit log) and at the end of the ATM session (to remind the user to collect their card), even if an error occurred. |

---

## How to Run

1. **Clone the repository:**
   ```bash
   git clone https://github.com/dakshraghava-web/atm-withdrawal-system.git
   cd atm-withdrawal-system
   ```

2. **Run the ATM application:**
   ```bash
   python atm_withdrawal.py
   ```
   *(Default PIN: `1234`)*

3. **Run the automated tests:**
   ```bash
   python -m unittest test_atm.py -v
   ```

---

## Project Structure

```text
atm-withdrawal-system/
├── atm_withdrawal.py   # Main ATM application (try, except, finally)
├── test_atm.py         # Unit tests covering valid & error scenarios
├── README.md           # Project documentation
└── .gitignore          # Python cache ignore rules
```
