import sys
import typing


def transform_content(content: str) -> str:
    """Append # character at the end of each line."""
    lines: list[str] = content.splitlines()
    transformed_lines: list[str] = [line + "#" for line in lines]
    if transformed_lines:
        return "\n".join(transformed_lines) + "\n"
    return ""


def stream_management(file_path: str) -> None:
    """Manage input/output and error streams across archive operations."""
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
        sys.stderr.write(f"[STDERR] Error opening file '{file_path}': {e}\n")
        return

    print("Transform data:")
    print("---")
    transformed: str = transform_content(content)
    print(transformed, end="" if transformed.endswith("\n") else "\n")
    print("---")

    sys.stdout.write("Enter new file name (or empty): ")
    sys.stdout.flush()
    line: str = sys.stdin.readline()
    dest_file: str = line.rstrip("\r\n")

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
        sys.stderr.write(f"[STDERR] Error opening file '{dest_file}': {e}\n")
        print("Data not saved.")


def main() -> None:
    """Validate arguments and trigger stream management."""
    if len(sys.argv) != 2:
        print("Usage: ft_stream_management.py <file>")
        return
    stream_management(sys.argv[1])


if __name__ == "__main__":
    main()
