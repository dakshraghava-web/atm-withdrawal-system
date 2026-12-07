"""
Project 2: Safe Calculator
Concepts used: ZeroDivisionError, ValueError
"""

OPERATIONS = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
    "*": lambda a, b: a * b,
    "/": lambda a, b: a / b,      # may raise ZeroDivisionError
    "%": lambda a, b: a % b,      # may raise ZeroDivisionError
    "**": lambda a, b: a ** b,
}


def calculate(a, op, b):
    if op not in OPERATIONS:
        raise ValueError(f"Unsupported operator '{op}'. Use one of {list(OPERATIONS)}")
    return OPERATIONS[op](a, b)


def run():
    print("=== Safe Calculator ===  (type 'q' to quit)")
    while True:
        try:
            first = input("\nFirst number : ").strip()
            if first.lower() == "q":
                break
            op = input("Operator (+ - * / % **): ").strip()
            second = input("Second number: ").strip()
            result = calculate(float(first), op, float(second))
        except ZeroDivisionError:
            print("Error: Division by zero is not allowed.")
        except ValueError as e:
            print(f"Error: Invalid input. {e}")
        except OverflowError:
            print("Error: Result is too large.")
        else:
            print(f"Result: {result}")
        finally:
            print("-" * 30)
    print("Calculator closed.")


if __name__ == "__main__":
    run()
