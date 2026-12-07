"""
Project 4: Bank Transaction System
Concepts used: Exception Handling, OOPs
"""
from datetime import datetime


class BankError(Exception):
    """Base class for banking errors."""


class InsufficientFundsError(BankError):
    def __init__(self, balance, amount):
        super().__init__(f"Insufficient funds. Balance Rs.{balance}, requested Rs.{amount}.")


class InvalidAmountError(BankError):
    def __init__(self, amount):
        super().__init__(f"Invalid amount: {amount}. Amount must be positive.")


class AccountNotFoundError(BankError):
    def __init__(self, acc_no):
        super().__init__(f"Account {acc_no} not found.")


class DuplicateAccountError(BankError):
    def __init__(self, acc_no):
        super().__init__(f"Account {acc_no} already exists.")


class Account:
    def __init__(self, acc_no, holder, balance=0):
        self.acc_no = acc_no
        self.holder = holder
        self._balance = balance
        self.history = []

    @property
    def balance(self):
        return self._balance

    def _log(self, kind, amount):
        self.history.append((datetime.now().strftime("%Y-%m-%d %H:%M:%S"), kind, amount, self._balance))

    def deposit(self, amount):
        if amount <= 0:
            raise InvalidAmountError(amount)
        self._balance += amount
        self._log("DEPOSIT", amount)

    def withdraw(self, amount):
        if amount <= 0:
            raise InvalidAmountError(amount)
        if amount > self._balance:
            raise InsufficientFundsError(self._balance, amount)
        self._balance -= amount
        self._log("WITHDRAW", amount)


class SavingsAccount(Account):
    MIN_BALANCE = 500

    def withdraw(self, amount):
        if amount > 0 and self._balance - amount < self.MIN_BALANCE:
            raise InsufficientFundsError(self._balance - self.MIN_BALANCE, amount)
        super().withdraw(amount)


class Bank:
    def __init__(self):
        self.accounts = {}

    def open_account(self, acc_no, holder, balance=0, savings=False):
        if acc_no in self.accounts:
            raise DuplicateAccountError(acc_no)
        if balance < 0:
            raise InvalidAmountError(balance)
        cls = SavingsAccount if savings else Account
        self.accounts[acc_no] = cls(acc_no, holder, balance)

    def get(self, acc_no):
        try:
            return self.accounts[acc_no]
        except KeyError:
            raise AccountNotFoundError(acc_no) from None

    def transfer(self, src, dst, amount):
        a, b = self.get(src), self.get(dst)
        a.withdraw(amount)
        try:
            b.deposit(amount)
        except BankError:
            a.deposit(amount)  # rollback
            raise


def _amount(prompt):
    try:
        return float(input(prompt))
    except ValueError:
        raise InvalidAmountError("non-numeric") from None


def run():
    print("=== Bank Transaction System ===")
    bank = Bank()
    bank.open_account("1001", "Amit", 10000)
    bank.open_account("1002", "Riya", 5000, savings=True)
    print("Demo accounts: 1001 (Amit, current), 1002 (Riya, savings, min bal Rs.500)")

    menu = ("\n1. Deposit  2. Withdraw  3. Transfer  4. Balance  "
            "5. Statement  6. Open account  7. Exit")
    while True:
        print(menu)
        choice = input("Choose: ").strip()
        try:
            if choice == "1":
                acc = bank.get(input("Account no: ").strip())
                acc.deposit(_amount("Amount: "))
                print(f"Deposited. New balance Rs.{acc.balance}")
            elif choice == "2":
                acc = bank.get(input("Account no: ").strip())
                acc.withdraw(_amount("Amount: "))
                print(f"Withdrawn. New balance Rs.{acc.balance}")
            elif choice == "3":
                src = input("From account: ").strip()
                dst = input("To account  : ").strip()
                bank.transfer(src, dst, _amount("Amount: "))
                print("Transfer successful.")
            elif choice == "4":
                acc = bank.get(input("Account no: ").strip())
                print(f"{acc.holder}'s balance: Rs.{acc.balance}")
            elif choice == "5":
                acc = bank.get(input("Account no: ").strip())
                if not acc.history:
                    print("No transactions yet.")
                for t in acc.history:
                    print(f"{t[0]} | {t[1]:<8} | Rs.{t[2]:<10} | Bal Rs.{t[3]}")
            elif choice == "6":
                no = input("New account no: ").strip()
                name = input("Holder name: ").strip()
                bal = _amount("Opening balance: ")
                kind = input("Savings account? (y/n): ").strip().lower() == "y"
                bank.open_account(no, name, bal, kind)
                print("Account opened.")
            elif choice == "7":
                break
            else:
                print("Invalid choice.")
        except BankError as e:
            print(f"Transaction failed: {e}")
        except (KeyboardInterrupt, EOFError):
            print()
            break
    print("Thank you for banking with us.")


if __name__ == "__main__":
    run()
