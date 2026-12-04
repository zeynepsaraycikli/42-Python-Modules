import sys
import typing


def transform_content(content: str) -> str:
    lines: list[str] = content.splitlines()
    transformed_lines: list[str] = [line + "#" for line in lines]
    if transformed_lines:
        return "\n".join(transformed_lines) + "\n"
    return ""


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
        sys.stderr.write(f"[STDERR] Error opening file '{file_path}': "
                         f"[Errno 2] No such file or directory: '{file_path}'")
        return
    except PermissionError:
        sys.stderr.write(f"[STDERR] Error opening file '{file_path}':"
                         f" [Errno 13] Permission denied: '{file_path}'")
        return
    except Exception as e:
        sys.stderr.write(f"[STDERR] Error opening file '{file_path}':{e}\n")

        return

    print("Transform data:")
    print("---")
    transformed: str = transform_content(content)
    print(transformed, end="")
    print("---")

    sys.stdout.write("Enter new file name (or empty): ")
    sys.stdout.flush()
    line: str = sys.stdin.readline()
    dest_file: str = line.rstrip("\r\n")
    if dest_file == "":
        print("Not saving data.")
    else:
        print(f"Saving data to '{dest_file}'")
        try:
            new_file: typing.IO[str] = open(dest_file, "w")
            new_file.write(transformed)
            new_file.close()
            print(f"Data saved in file '{dest_file}'.")
        except Exception as e:
            sys.stderr.write(f"[STDERR] Error opening file "
                             f"'{dest_file}': {e}\n")
            print("Data not saved.")
            return


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: ft_stream_management.py <file>")
    else:
        ft_ancient_text(sys.argv[1])
