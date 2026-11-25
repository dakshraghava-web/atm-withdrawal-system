"""
ATM Withdrawal System
=====================
Category : 5. Exception Handling-based projects
Project  : 1. ATM Withdrawal System
Concepts : try, except, finally

A clean, interactive console-based ATM Withdrawal System built in Python
to demonstrate robust exception handling using `try`, `except`, and `finally`.
"""

from datetime import datetime


class InsufficientBalanceError(Exception):
    """Raised when the requested withdrawal exceeds the available balance."""


class InvalidAmountError(Exception):
    """Raised when the entered amount is zero, negative, or invalid for ATM dispensing."""


class DailyLimitExceededError(Exception):
    """Raised when a withdrawal exceeds the per-transaction/daily ATM limit."""


# Default ATM configuration
INITIAL_BALANCE = 10000.0
DAILY_WITHDRAWAL_LIMIT = 5000.0
ATM_PIN = "1234"
MIN_DENOMINATION = 100


def get_note_breakdown(amount: int) -> dict[int, int]:
    """Return a breakdown of currency notes (500, 200, 100) for a valid amount."""
    breakdown: dict[int, int] = {}
    remaining = amount
    for note in (500, 200, 100):
        count, remaining = divmod(remaining, note)
        if count > 0:
            breakdown[note] = count
    return breakdown


def withdraw_money(
    balance: float,
    amount_input: str,
    withdrawn_today: float = 0.0,
    daily_limit: float = DAILY_WITHDRAWAL_LIMIT,
) -> tuple[float, float, dict]:
    """
    Process a single ATM withdrawal using try, except, and finally.

    Returns:
        (new_balance, new_withdrawn_today, transaction_record)
    """
    status = "FAILED"
    message = ""
    amount = 0.0
    notes: dict[int, int] = {}

    try:
        # Step 1: Parse user input (raises ValueError if not a valid number)
        amount = float(amount_input.strip())

        # Step 2: Validate business rules
        if amount <= 0:
            raise InvalidAmountError("Withdrawal amount must be greater than Rs. 0.")

        if amount % MIN_DENOMINATION != 0:
            raise InvalidAmountError(
                f"Amount must be a multiple of Rs. {MIN_DENOMINATION} (e.g., 100, 200, 500)."
            )

        if withdrawn_today + amount > daily_limit:
            remaining_limit = daily_limit - withdrawn_today
            raise DailyLimitExceededError(
                f"Daily limit of Rs. {daily_limit:,.2f} exceeded. "
                f"Remaining limit today: Rs. {remaining_limit:,.2f}."
            )

        if amount > balance:
            raise InsufficientBalanceError(
                f"Insufficient balance! Available: Rs. {balance:,.2f}, "
                f"Requested: Rs. {amount:,.2f}."
            )

        # Step 3: Complete withdrawal
        balance -= amount
        withdrawn_today += amount
        notes = get_note_breakdown(int(amount))
        status = "SUCCESS"
        message = f"Dispensed Rs. {amount:,.2f} successfully."

    except ValueError:
        # Catches non-numeric input like 'abc', empty string, or symbols
        message = "Invalid input! Please enter a valid numeric amount."

    except InvalidAmountError as err:
        # Catches zero, negative, or non-multiple of 100 amounts
        message = str(err)

    except DailyLimitExceededError as err:
        # Catches withdrawals exceeding the daily ATM limit
        message = str(err)

    except InsufficientBalanceError as err:
        # Catches withdrawals larger than the account balance
        message = str(err)

    except Exception as err:
        # Fallback safety net for any unexpected runtime error
        message = f"Unexpected error occurred: {err}"

    finally:
        # ALWAYS executes — whether the withdrawal succeeded or raised an exception
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        record = {
            "timestamp": timestamp,
            "type": "WITHDRAWAL",
            "amount": amount,
            "status": status,
            "message": message,
            "balance_after": balance,
            "notes": notes,
        }

    return balance, withdrawn_today, record


def deposit_money(balance: float, amount_input: str) -> tuple[float, dict]:
    """Process a cash deposit using try, except, and finally."""
    status = "FAILED"
    message = ""
    amount = 0.0

    try:
        amount = float(amount_input.strip())
        if amount <= 0:
            raise InvalidAmountError("Deposit amount must be greater than Rs. 0.")
        balance += amount
        status = "SUCCESS"
        message = f"Deposited Rs. {amount:,.2f} successfully."

    except ValueError:
        message = "Invalid input! Please enter a valid numeric amount."

    except InvalidAmountError as err:
        message = str(err)

    finally:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        record = {
            "timestamp": timestamp,
            "type": "DEPOSIT",
            "amount": amount,
            "status": status,
            "message": message,
            "balance_after": balance,
            "notes": {},
        }

    return balance, record


def print_receipt(record: dict) -> None:
    """Print a clean formatted ATM transaction receipt."""
    print("\n" + "-" * 46)
    print("             PYTHON ATM RECEIPT")
    print("-" * 46)
    print(f" Time    : {record['timestamp']}")
    print(f" Type    : {record['type']}")
    print(f" Status  : {record['status']}")
    print(f" Details : {record['message']}")
    if record["notes"]:
        notes_str = ", ".join(
            f"Rs.{note} x {count}" for note, count in record["notes"].items()
        )
        print(f" Notes   : {notes_str}")
    print(f" Balance : Rs. {record['balance_after']:,.2f}")
    print("-" * 46)
    print(" [finally] Transaction log updated safely.")
    print("-" * 46)


def authenticate_user(correct_pin: str = ATM_PIN, max_attempts: int = 3) -> bool:
    """Verify the user's 4-digit PIN with exception-safe input handling."""
    print("=" * 46)
    print("      WELCOME TO PYTHON ATM SYSTEM")
    print("=" * 46)

    for attempt in range(1, max_attempts + 1):
        try:
            entered_pin = input(f"Enter 4-digit PIN (Attempt {attempt}/{max_attempts}): ").strip()
            if not entered_pin.isdigit() or len(entered_pin) != 4:
                raise ValueError("PIN must be exactly 4 digits.")
            if entered_pin == correct_pin:
                print("\nAuthentication successful! Welcome.\n")
                return True
            print("Incorrect PIN. Please try again.")
        except ValueError as err:
            print(f"Input Error: {err}")
        except KeyboardInterrupt:
            print("\nSession cancelled by user.")
            return False
        finally:
            if attempt == max_attempts:
                print("PIN verification phase completed.")

    print("Too many failed attempts. Card temporarily locked for security.")
    return False


def main() -> None:
    """Run the interactive ATM Withdrawal System."""
    balance = INITIAL_BALANCE
    withdrawn_today = 0.0
    history: list[dict] = []

    if not authenticate_user():
        return

    try:
        while True:
            print("\n========== ATM MAIN MENU ==========")
            print("1. Check Balance")
            print("2. Withdraw Cash")
            print("3. Deposit Cash")
            print("4. View Transaction History")
            print("5. Exit")
            print("===================================")

            choice = input("Select an option (1-5): ").strip()

            if choice == "1":
                print(f"\nCurrent Account Balance : Rs. {balance:,.2f}")
                print(
                    f"Remaining Daily Limit   : Rs. {DAILY_WITHDRAWAL_LIMIT - withdrawn_today:,.2f}"
                )

            elif choice == "2":
                amount_str = input("Enter amount to withdraw (multiples of Rs. 100): ")
                balance, withdrawn_today, record = withdraw_money(
                    balance, amount_str, withdrawn_today
                )
                history.append(record)
                print_receipt(record)

            elif choice == "3":
                amount_str = input("Enter amount to deposit: ")
                balance, record = deposit_money(balance, amount_str)
                history.append(record)
                print_receipt(record)

            elif choice == "4":
                print("\n--- Transaction History ---")
                if not history:
                    print("No transactions recorded yet.")
                else:
                    for idx, item in enumerate(history, start=1):
                        print(
                            f"{idx}. [{item['timestamp']}] {item['type']} | "
                            f"{item['status']} | Rs. {item['amount']:,.2f} | "
                            f"{item['message']}"
                        )

            elif choice == "5":
                print("\nExiting ATM...")
                break

            else:
                print("Invalid choice! Please select a number between 1 and 5.")

    except KeyboardInterrupt:
        print("\n\nSession interrupted by user.")

    finally:
        # Always executes when the ATM session ends, even after an error or Ctrl+C
        print("\n" + "=" * 46)
        print(" Thank you for using Python ATM System!")
        print(" Please remember to collect your card.")
        print("=" * 46)


if __name__ == "__main__":
    main()
