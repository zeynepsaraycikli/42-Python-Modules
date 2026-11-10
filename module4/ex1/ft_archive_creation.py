import sys
import typing


def transform_content(content: str) -> str:
    """Append # character at the end of each line."""
    lines: list[str] = content.splitlines()
    transformed_lines: list[str] = [line + "#" for line in lines]
    if transformed_lines:
        return "\n".join(transformed_lines) + "\n"
    return ""


def archive_creation(file_path: str) -> None:
    """Recover file, transform content with 2087 protocol and optionally save."""
    print("=== Cyber Archives Recovery & Preservation ===")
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
        return

    print("Transform data:")
    print("---")
    transformed: str = transform_content(content)
    print(transformed, end="" if transformed.endswith("\n") else "\n")
    print("---")

    dest_file: str = input("Enter new file name (or empty): ")
    if dest_file == "":
        print("Not saving data.")
        return

    print(f"Saving data to '{dest_file}'")
    try:
        out_f: typing.IO[str] = open(dest_file, "w")
        out_f.write(transformed)
        out_f.close()
        print(f"Data saved in file '{dest_file}'.")
    except Exception as e:
        print(f"Error saving file '{dest_file}': {e}")


def main() -> None:
    """Validate arguments and trigger archive creation."""
    if len(sys.argv) != 2:
        print("Usage: ft_archive_creation.py <file>")
        return
    archive_creation(sys.argv[1])


if __name__ == "__main__":
    main()
