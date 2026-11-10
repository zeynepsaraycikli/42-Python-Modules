import sys
import typing


def recover_ancient_text(file_path: str) -> None:
    """Read and display ancient text file contents with archive formatting."""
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
    except Exception as e:
        print(f"Error opening file '{file_path}': {e}")


def main() -> None:
    """Validate arguments and trigger archive recovery."""
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
        return
    recover_ancient_text(sys.argv[1])


if __name__ == "__main__":
    main()
