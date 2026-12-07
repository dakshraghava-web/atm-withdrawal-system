"""
Project 5: File Reading Application
Concepts used: File Handling, Exception Handling
"""
import os

DEFAULT_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sample_data", "sample.txt")


def read_file(path):
    """Read a text file and return its content. Raises standard file exceptions."""
    f = None
    try:
        f = open(path, "r", encoding="utf-8")
        return f.read()
    finally:
        if f:
            f.close()
            print("[file closed]")


def show_stats(text):
    lines = text.splitlines()
    words = text.split()
    print(f"Lines: {len(lines)} | Words: {len(words)} | Characters: {len(text)}")


def run():
    print("=== File Reading Application ===")
    print(f"(Press Enter to use the sample file: {DEFAULT_FILE})")
    while True:
        path = input("\nFile path (or 'q' to quit): ").strip().strip('"')
        if path.lower() == "q":
            break
        path = path or DEFAULT_FILE
        try:
            content = read_file(path)
        except FileNotFoundError:
            print(f"Error: '{path}' does not exist.")
        except IsADirectoryError:
            print(f"Error: '{path}' is a folder, not a file.")
        except PermissionError:
            print(f"Error: No permission to read '{path}'.")
        except UnicodeDecodeError:
            print("Error: File is not a readable UTF-8 text file.")
        except OSError as e:
            print(f"Error: Could not read file ({e}).")
        else:
            print("-" * 40)
            print(content if content else "(file is empty)")
            print("-" * 40)
            show_stats(content)
    print("Application closed.")


if __name__ == "__main__":
    run()
