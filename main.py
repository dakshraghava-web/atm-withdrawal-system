"""Interactive CLI for the ATM Withdrawal System."""

from atm import ATMSystem
from exceptions import ATMError, AccountLockedError


def authenticate(atm: ATMSystem) -> bool:
    """Prompt the user for their PIN using try/except/finally."""
    while not atm.is_locked:
        try:
            entered_pin = input("Enter your 4-digit PIN: ").strip()
            if atm.verify_pin(entered_pin):
                print(f"\nWelcome, {atm.account_holder}!")
                return True
        except AccountLockedError as exc:
            print(f"\n[SECURITY ALERT] {exc}")
            return False
        except ATMError as exc:
            print(f"[ERROR] {exc}")
        except (KeyboardInterrupt, EOFError):
            print("\nAuthentication cancelled.")
            return False
    return False


def main() -> None:
    """Run the interactive ATM session."""
    atm = ATMSystem(
        account_holder="Alex",
        pin="1234",
        initial_balance=10000.0,
        daily_limit=5000.0,
    )

    print("=== Welcome to the ATM Withdrawal System ===")
    print("(Demo PIN: 1234 | Initial Balance: 10000.00 | Daily Limit: 5000.00)\n")

    try:
        if not authenticate(atm):
            return

        while True:
            print("\n--- ATM Menu ---")
            print("1. Check Balance")
            print("2. Withdraw Cash")
            print("3. Deposit Cash")
            print("4. Transaction History")
            print("5. Exit")

            try:
                choice = input("Select an option (1-5): ").strip()

                if choice == "1":
                    print(f"Current Balance: {atm.check_balance():.2f}")

                elif choice == "2":
                    raw_amount = input("Enter withdrawal amount: ").strip()
                    try:
                        new_balance = atm.withdraw(raw_amount)
                        print(f"Please collect your cash. New Balance: {new_balance:.2f}")
                    except ATMError as exc:
                        print(f"[WITHDRAWAL FAILED] {exc}")
                    finally:
                        print("Withdrawal attempt processed.")

                elif choice == "3":
                    raw_amount = input("Enter deposit amount: ").strip()
                    try:
                        new_balance = atm.deposit(raw_amount)
                        print(f"Deposit successful. New Balance: {new_balance:.2f}")
                    except ATMError as exc:
                        print(f"[DEPOSIT FAILED] {exc}")
                    finally:
                        print("Deposit attempt processed.")

                elif choice == "4":
                    if not atm.transaction_log:
                        print("No transactions recorded yet.")
                    else:
                        print("\n--- Transaction History ---")
                        for entry in atm.transaction_log:
                            print(entry)

                elif choice == "5":
                    print("Exiting ATM...")
                    break

                else:
                    print("[ERROR] Invalid menu choice. Please enter 1 to 5.")

            except (KeyboardInterrupt, EOFError):
                print("\nSession interrupted by user.")
                break

    finally:
        print("\nThank you for using the ATM Withdrawal System. Please take your card.")


if __name__ == "__main__":
    main()
