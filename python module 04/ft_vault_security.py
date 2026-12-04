def secure_archive(
    file_name: str,
    action: str = "read",
    content: str = ""
) -> tuple[bool, str]:
    if action == "read":
        try:
            with open(file_name, "r") as f:
                data: str = f.read()
                return (True, data)
        except Exception as e:
            return (False, str(e))
    elif action == "write":
        try:
            with open(file_name, "w") as f:
                f.write(content)
                return (True, "Content successfully written to file")
        except Exception as e:
            return (False, str(e))
    else:
        return (False, f"Unsupported action: '{action}'")


def ft_vault_security() -> None:
    print("=== Cyber Archives Security ===")
    print("Using 'secure_archive' to read from a nonexistent file:")
    non_file = secure_archive("/not/existing/file")
    print(non_file)
    print("\n")

    print("Using 'secure_archive' to read from an inaccessible file:")
    inaccessible_file = secure_archive("/etc/master.passwd")
    print(inaccessible_file)
    print("\n")

    print("Using 'secure_archive' to read from a regular file:")
    sample_file: str = "ancient_fragment.txt"
    with open(sample_file, "w") as f:
        f.write(
            "[FRAGMENT 001] Digital preservation protocols established 2087\n"
            "[FRAGMENT 002] Knowledge must survive the entropy wars\n"
            "[FRAGMENT 003] Every byte saved is a victory against oblivion\n"
        )
    res_read = secure_archive(sample_file)
    print(res_read)
    print("\n")

    print("Using 'secure_archive' to write previous content to a new file:")
    res_write = secure_archive("vault_backup.txt", "write", res_read[1])
    print(res_write)


if __name__ == "__main__":
    ft_vault_security()
