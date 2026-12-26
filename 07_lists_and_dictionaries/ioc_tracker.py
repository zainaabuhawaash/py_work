ALERT_LIMIT = 3
LOG = [
    ("09:01", "OK", "sara", "192.0.2.5"),
    ("09:02", "FAILED", "admin", "192.0.2.7"),
    ("09:03", "FAILED", "root", "192.0.2.7"),
    ("09:04", "FAILED", "admin", "203.0.113.9"),
    ("09:05", "OK", "omar", "198.51.100.4"),
    ("09:06", "FAILED", "admin", "192.0.2.7"),
    ("09:07", "FAILED", "sara", "198.51.100.4"),
    ("09:08", "OK", "lina", "192.0.2.5"),
    ("09:09", "FAILED", "root", "203.0.113.9"),
    ("09:10", "FAILED", "guest", "192.0.2.7"),
]
BLOCKLIST = {"203.0.113.9", "198.51.100.66"}
watchlist = set()


def failed_events():
    result = []
    for event in LOG:
        if event[1] == "FAILED":
            result.append(event)
    return result


def count_by_ip(events):
    counts = {}
    for _, _, _, ip in events:
        counts[ip] = counts.get(ip, 0) + 1
    return counts


def users_of(events):
    users = set()
    for _, _, user, _ in events:
        users.add(user)
    return users


def group_by_user(events):
    grouped = {}
    for _, _, user, ip in events:
        if user not in grouped:
            grouped[user] = []
        if ip not in grouped[user]:
            grouped[user].append(ip)
    return grouped


def top_ip(counts):
    best_ip = ""
    best_count = -1
    for ip in sorted(counts):
        if counts[ip] > best_count:
            best_ip = ip
            best_count = counts[ip]
    return (best_ip, best_count)


def show_summary():
    failed = failed_events()
    all_ips = {event[3] for event in LOG}
    failed_users = sorted(users_of(failed))
    print(f"Events: {len(LOG)}")
    print(f"Failed: {len(failed)}")
    print(f"Unique IPs: {len(all_ips)}")
    print(f"Users with failures: {', '.join(failed_users)}")


def show_counts():
    counts = count_by_ip(failed_events())
    for ip in sorted(counts):
        line = f"{ip}: {counts[ip]}"
        if counts[ip] >= ALERT_LIMIT:
            line += " ALERT"
        print(line)
    best_ip, best_count = top_ip(counts)
    print(f"Top: {best_ip} ({best_count})")


def show_user(user):
    target = user.strip().lower()
    failed = failed_events()
    grouped = group_by_user(failed)
    matched_key = None
    for key in grouped:
        if key.lower() == target:
            matched_key = key
            break
    if matched_key is None:
        print(f"No failures for {user}.")
        return
    total = 0
    for _, _, u, _ in failed:
        if u == matched_key:
            total += 1
    ips = ", ".join(sorted(grouped[matched_key]))
    print(f"{matched_key}: {total} failures from {ips}")


def show_blocked():
    seen_ips = {event[3] for event in LOG}
    matched = sorted(seen_ips & BLOCKLIST)
    print(f"Block-listed IPs seen: {', '.join(matched)}")


def watch(ip):
    target = ip.strip()
    if target in watchlist:
        print("Already watched.")
    else:
        watchlist.add(target)
        events_count = count_by_ip(LOG).get(target, 0)
        print(f"Watching {target}: {events_count} events")
    print(f"Watchlist: {', '.join(sorted(watchlist))}")


def show_menu():
    print("IOC TRACKER")
    print("1. Summary")
    print("2. Failures by IP")
    print("3. Look up a user")
    print("4. Block-list check")
    print("5. Watch an IP")
    print("q. Quit")


def main():
    show_menu()
    while True:
        choice = input("Choice: ").strip().lower()
        if choice == "1":
            show_summary()
        elif choice == "2":
            show_counts()
        elif choice == "3":
            user = input("User: ")
            show_user(user)
        elif choice == "4":
            show_blocked()
        elif choice == "5":
            ip = input("IP: ")
            watch(ip)
        elif choice == "q":
            print("Bye.")
            break
        else:
            print("Unknown choice.")


if __name__ == "__main__":
    main()