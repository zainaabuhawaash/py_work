Max_login_attempts = 5

username = input("Enter username: ")
failed_attempts = int(input("failed login attempts: "))

attempts_remaining = Max_login_attempts - failed_attempts
print("=" * 30 ,"login report" , "=" * 30)
print(f"Username:\t\t {username}")
print(f"Failed attempts: \t{failed_attempts}")
print(f"Attempts remaining: \t{attempts_remaining}")