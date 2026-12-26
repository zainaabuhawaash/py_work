ALERT_LIMIT = 3
LOG = """09:01 OK user=sara ip=192.0.2.5
09:02 FAILED user=admin ip=192.0.2.7
09:02 FAILED user=admin ip=192.0.2.7
09:03 FAILED user=root ip=192.0.2.7
09:04 OK user=omar ip=198.51.100.4
09:06 FAILED user=Sara ip=203.0.113.9
09:07 FAILED user=test ip=192.0.2.7
09:09 OK user=admin ip=192.0.2.5
09:12 FAILED user=guest ip=203.0.113.9
09:15 OK user=lina ip=198.51.100.8"""


def get_field(line, name):
    target = name + "="
    start = line.find(target)
    if start == -1:
        return ""
    start += len(target)
    end = line.find(" ", start)
    if end == -1:
        return line[start:]
    return line[start:end]


def get_status(line):
    words = line.split()
    if len(words) < 2:
        return ""
    return words[1]


def count_status(status):
    total = 0
    for line in LOG.splitlines():
        if get_status(line) == status:
            total += 1
    return total


def show_summary():
    lines = LOG.splitlines()
    print(f"Lines: {len(lines)}")
    print(f"Failed: {count_status('FAILED')}")
    print(f"OK: {count_status('OK')}")


def search(keyword):
    needle = keyword.lower()
    matches = 0
    for number, line in enumerate(LOG.splitlines(), start=1):
        if needle in line.lower():
            print(f"{number}: {line}")
            matches += 1
    print(f"Matches: {matches}")


def ip_report(ip):
    count = 0
    for line in LOG.splitlines():
        if get_field(line, "ip") == ip and get_status(line) == "FAILED":
            time_str = line.split()[0]
            user = get_field(line, "user")
            print(f"{time_str} {user}")
            count += 1
    print(f"Failed logins from {ip}: {count}")
    if count >= ALERT_LIMIT:
        print("ALERT: possible password guessing.")


def mask(word):
    if len(word) <= 2:
        return "*" * len(word)
    return word[0] + ("*" * (len(word) - 2)) + word[-1]


def show_masked():
    output = LOG
    users = []
    for line in LOG.splitlines():
        user = get_field(line, "user")
        if user != "" and user not in users:
            users.append(user)
    for user in users:
        output = output.replace(f"user={user}", f"user={mask(user)}")
    print(output)


def show_menu():
    print("AUTH LOG ANALYZER")
    print("1. Summary")
    print("2. Search")
    print("3. IP report")
    print("4. Masked log")
    print("q. Quit")


def main():
    show_menu()
    while True:
        choice = input("Choice: ").strip().lower()
        if choice == "1":
            show_summary()
        elif choice == "2":
            keyword = input("Keyword: ")
            search(keyword)
        elif choice == "3":
            ip = input("IP: ")
            ip_report(ip)
        elif choice == "4":
            show_masked()
        elif choice == "q":
            print("Bye.")
            break
        else:
            print("Unknown choice.")


if __name__ == "__main__":
    main()