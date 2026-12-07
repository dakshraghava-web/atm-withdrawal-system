"""
Exception Handling-based Projects - main menu
Run:  python main.py
"""
import atm_withdrawal_system
import safe_calculator
import student_marks_validator
import bank_transaction_system
import file_reading_application

PROJECTS = {
    "1": ("ATM Withdrawal System", atm_withdrawal_system.run),
    "2": ("Safe Calculator", safe_calculator.run),
    "3": ("Student Marks Validator", student_marks_validator.run),
    "4": ("Bank Transaction System", bank_transaction_system.run),
    "5": ("File Reading Application", file_reading_application.run),
}


def main():
    while True:
        print("\n===== Exception Handling Projects =====")
        for key, (name, _) in PROJECTS.items():
            print(f"{key}. {name}")
        print("0. Exit")
        try:
            choice = input("Select project: ").strip()
        except (KeyboardInterrupt, EOFError):
            break
        if choice == "0":
            break
        if choice in PROJECTS:
            PROJECTS[choice][1]()
        else:
            print("Invalid choice, try again.")
    print("Goodbye!")


if __name__ == "__main__":
    main()
