def count_ips(ips):
    counts = {}
    for ip in ips:
        counts[ip] = counts.get(ip, 0) + 1
    return counts


def most_frequent(counts):
    best_ip = ""
    best_count = -1
    for ip in sorted(counts):
        if counts[ip] > best_count:
            best_ip = ip
            best_count = counts[ip]
    return (best_ip, best_count)


def main():
    raw = input("IP addresses: ").strip()
    if raw == "":
        print("No addresses.")
        return
    ips = raw.split()
    print(f"ip addresses: {ips}")
    counts = count_ips(ips)
    print(f"Total: {len(ips)}")
    print(f"Unique: {len(counts)}")
    for ip in sorted(counts):
        print(f"{ip}: {counts[ip]}")
    top_ip, top_count = most_frequent(counts)
    print(f"Most frequent: {top_ip} ({top_count})")


if __name__ == "__main__":
    main()