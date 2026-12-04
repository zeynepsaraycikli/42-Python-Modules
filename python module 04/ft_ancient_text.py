import sys
import typing


def ft_ancient_text(file_path: str) -> None:
    print("=== Cyber Archives Recovery ===")
    print(f"Accessing file '{file_path}'")
    try:
        f: typing.IO[str] = open(file_path, "r")
        content: str = f.read()
        f.close()
        print("---")
        print(content, end="" if content.endswith("\n") else "\n")
        print("---")
        print(f"File '{file_path}' closed.")
    except FileNotFoundError:
        print(f"Error opening file '{file_path}': "
              f"[Errno 2] No such file or directory: '{file_path}'")
    except PermissionError:
        print(f"Error opening file '{file_path}': "
              f"[Errno 13] Permission denied: '{file_path}'")
    except Exception as e:
        print(f"Error opening file '{file_path}': {e}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
    else:
        ft_ancient_text(sys.argv[1])
