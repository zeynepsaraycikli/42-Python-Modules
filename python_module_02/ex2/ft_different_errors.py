from typing import Any


def garden_operations(operation_number: int) -> None:
    if operation_number == 0:
        # ValueError: bad data provided to int()
        int("abc")
    elif operation_number == 1:
        # ZeroDivisionError: divide by zero
        _ = 10 / 0
    elif operation_number == 2:
        # FileNotFoundError: non-existent file
        open("/non/existent/file")
    elif operation_number == 3:
        # TypeError: mixing incompatible types (str + int)
        bad_val: Any = 10
        _ = "garden" + bad_val
    else:
        # Other values simply return
        return


def test_error_types() -> None:
    print("=== Garden Error Types Demo ===")

    for op in range(5):
        print(f"Testing operation {op}...")
        try:
            garden_operations(op)
            print("Operation completed successfully")
        except (ValueError, ZeroDivisionError, FileNotFoundError, TypeError) as e:
            print(f"Caught {e.__class__.__name__}: {e}")

    print("All error types tested successfully!")


if __name__ == "__main__":
    test_error_types()
