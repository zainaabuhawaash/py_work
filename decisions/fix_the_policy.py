# fix_the_policy.py
# Check a new password against an example policy.
MIN_LENGTH = 12

username = input("Username: ")
password = input("New password: ")

# Bug 1: Syntax error 
if len(password) < MIN_LENGTH:
    print("- Too short.")

#Bug 2:  Semantic error
if password == username:
    print("- Same as the username.")

#Bug 3:  Semantic errors
if len(password) >= 16:
    strength = "long"
elif len(password) >= MIN_LENGTH:
    strength = "acceptable"
else:
    strength = "short"

print(f"Length: {len(password)} ({strength})")