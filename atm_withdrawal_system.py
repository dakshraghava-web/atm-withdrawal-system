"""
Project 1: ATM Withdrawal System
Concepts used: try, except, finally
"""


class ATM:
    MAX_PIN_ATTEMPTS = 3
    DAILY_LIMIT = 20000

    def __init__(self, pin="1234", balance=50000):
        self._pin = pin
        self.balance = balance
        self.withdrawn_today = 0

    def verify_pin(self):
        for attempt in range(1, self.MAX_PIN_ATTEMPTS + 1):
            entered = input("Enter 4-digit PIN: ").strip()
            if entered == self._pin:
                print("PIN verified.\n")
                return True
            print(f"Wrong PIN. Attempts left: {self.MAX_PIN_ATTEMPTS - attempt}")
        print("Card blocked. Too many wrong attempts.")
        return False

    def withdraw(self):
        try:
            amount = int(input("Enter amount to withdraw: "))
            if amount <= 0:
                raise ValueError("Amount must be greater than zero.")
            if amount % 100 != 0:
                raise ValueError("Amount must be a multiple of 100.")
            if amount > self.balance:
                raise ValueError("Insufficient balance.")
            if self.withdrawn_today + amount > self.DAILY_LIMIT:
                raise ValueError(f"Daily limit of Rs.{self.DAILY_LIMIT} exceeded.")
            self.balance -= amount
            self.withdrawn_today += amount
        except ValueError as e:
            print(f"Withdrawal failed: {e}")
        else:
            print(f"Please collect your cash: Rs.{amount}")
        finally:
            print(f"Current balance: Rs.{self.balance}\n")


def run():
    print("=== ATM Withdrawal System ===  (demo PIN: 1234)")
    atm = ATM()
    try:
        if not atm.verify_pin():
            return
        while True:
            print("1. Check balance\n2. Withdraw cash\n3. Exit")
            choice = input("Choose: ").strip()
            if choice == "1":
                print(f"Balance: Rs.{atm.balance}\n")
            elif choice == "2":
                atm.withdraw()
            elif choice == "3":
                break
            else:
                print("Invalid choice.\n")
    except (KeyboardInterrupt, EOFError):
        print("\nSession interrupted.")
    finally:
        print("Card ejected. Thank you for using the ATM.")


if __name__ == "__main__":
    run()
