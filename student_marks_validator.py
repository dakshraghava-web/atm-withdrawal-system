"""
Project 3: Student Marks Validator
Concepts used: Custom Exceptions
"""


class MarksError(Exception):
    """Base class for all marks-related errors."""


class NegativeMarksError(MarksError):
    def __init__(self, marks):
        super().__init__(f"Marks cannot be negative (got {marks}).")


class MarksOutOfRangeError(MarksError):
    def __init__(self, marks, maximum):
        super().__init__(f"Marks {marks} exceed the maximum of {maximum}.")


class InvalidMarksFormatError(MarksError):
    def __init__(self, raw):
        super().__init__(f"'{raw}' is not a valid number.")


class EmptyNameError(MarksError):
    def __init__(self):
        super().__init__("Student name cannot be empty.")


def validate_name(name):
    if not name.strip():
        raise EmptyNameError()
    return name.strip().title()


def validate_marks(raw, maximum=100):
    try:
        marks = float(raw)
    except ValueError:
        raise InvalidMarksFormatError(raw) from None
    if marks < 0:
        raise NegativeMarksError(marks)
    if marks > maximum:
        raise MarksOutOfRangeError(marks, maximum)
    return marks


def grade(percentage):
    if percentage >= 90: return "A+"
    if percentage >= 80: return "A"
    if percentage >= 70: return "B"
    if percentage >= 60: return "C"
    if percentage >= 40: return "D"
    return "F"


def run():
    print("=== Student Marks Validator ===")
    subjects = ["Maths", "Science", "English", "Computer"]
    try:
        name = validate_name(input("Student name: "))
    except EmptyNameError as e:
        print(f"Validation error: {e}")
        return

    marks_list = []
    for subject in subjects:
        while True:
            try:
                marks_list.append(validate_marks(input(f"Marks in {subject} (0-100): ")))
                break
            except MarksError as e:
                print(f"Validation error: {e} Try again.")

    total = sum(marks_list)
    pct = total / (len(subjects) * 100) * 100
    print(f"\nReport for {name}")
    for s, m in zip(subjects, marks_list):
        print(f"  {s:<10}: {m:g}")
    print(f"  Total     : {total:g}/{len(subjects) * 100}")
    print(f"  Percentage: {pct:.2f}%   Grade: {grade(pct)}")


if __name__ == "__main__":
    run()
