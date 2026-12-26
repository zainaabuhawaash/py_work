def is_valid_part(part):
    if not part.isdecimal():
        return False
    return int(part) <= 255


def ip_problem(address):
    if address.count(".") != 3:
        return "it needs exactly 3 dots."

    parts = address.split(".")
    for part in parts:
        if part == "":
            return " empty."
        if not is_valid_part(part):
            return f"{part} is not a num from 0 to 255."

    return ""


def main():
    address = input("IPv4 address: ").strip()
    print(f"ipv4 address: {address}")
    problem = ip_problem(address)
    if problem == "":
        print(f"{address} is valid.")
    else:
        print(f"Invalid: {problem}")

if __name__ == "__main__":
    main()