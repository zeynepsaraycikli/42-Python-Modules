def garden_operations(operation_number: int) -> None:
    if operation_number == 0:
        int("abc")
    elif operation_number == 1:
        13 / 0
    elif operation_number == 2:
        open("/non/existent/file")
    elif operation_number == 3:
        "garden" + 3
    else:
        return


def test_error_types() -> None:
    print("=== Garden Error Types Demo ===")

    for op in range(0, 5):
        print(f"Testing operation {op}...")
        try:
            garden_operations(op)
            print("Operation completed successfully")
        except (ValueError) as e:
            print(f"Caught {ValueError.__name__}: {e}")
        except (ZeroDivisionError) as e:
            print(f"Caught {ZeroDivisionError.__name__}: {e}")
        except (FileNotFoundError, TypeError) as e:
            print(f"Caught {e.__class__.__name__}: {e}")

    print("\nAll error types tested successfully!")


if __name__ == "__main__":
    test_error_types()
