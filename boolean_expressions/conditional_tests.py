user = "analyst"
role = "viewer"
failed = 3
port = 22

print("Is user != analyst? I predict True.")
print(user != "analyst")

print("\nIs role != admin? I predict True.")
print(role != "admin")

print("\nIs failed > 3? I predict False.")
print(failed > 3)

print("\nIs port < 22? I predict False.")
print(port < 22)

print("\nIs failed >= 3? I predict True.")
print(failed >= 3)

print("\nIs port <= 22? I predict True.")
print(port <= 22)

print("\nIs user == admin? I predict False.")
print(user == "admin")

print("\nIs role == viewer and port == 22? I predict True.")
print(role == "viewer" and port == 22)

print("\nIs failed < 3 or role == admin? I predict False.")
print(failed < 3 or role == "admin")

print("\nIs not user == guest? I predict True.")
print(not (user == "guest"))