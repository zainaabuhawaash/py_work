start = int(input("Start port: "))
end = int(input("End port: "))

portc = 0

for port in range(start, end + 1):
    if port < 1024:
        category = "system"
    elif port <= 49151:
        category = "user"
    else:
        category = "dynamic"

    print(f"{port}: {category}")
    ports_c += 1

print(f"Ports checked: {portc}")