# ATM Withdrawal System

An exception-handling-based Python project demonstrating **`try`**, **`except`**, and **`finally`** blocks in a realistic ATM Withdrawal System.

## Concepts Used
- **`try` / `except` / `finally`**:
  - `try`: Executes input parsing, PIN verification, and balance/limit validation.
  - `except`: Catches both built-in exceptions (`ValueError`, `TypeError`, `KeyboardInterrupt`, `EOFError`) and custom ATM exceptions (`InvalidPinError`, `AccountLockedError`, `InvalidAmountError`, `InsufficientFundsError`, `DailyLimitExceededError`).
  - `finally`: Guarantees transaction logging on every withdrawal/deposit attempt and prints a safe session-closing message when exiting.

## Project Structure
- `exceptions.py` — Custom exception classes for ATM error cases.
- `atm.py` — `ATMSystem` class containing core account, PIN, withdrawal, and deposit logic.
- `main.py` — Interactive command-line ATM interface.
- `test_atm.py` — Unit tests covering valid transactions and all exception paths.

## How to Run

### Run the interactive ATM CLI
```bash
python main.py
```
Default demo credentials:
- **PIN:** `1234`
- **Initial Balance:** `10000.00`
- **Daily Withdrawal Limit:** `5000.00`

### Run the unit tests
```bash
python -m unittest test_atm.py -v
```
