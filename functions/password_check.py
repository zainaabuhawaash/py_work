def long_enough(p, m=8):
    """Return True if password length is at least minimum."""
    return len(p) >= m


def differs_from_username(p, u):
    """Return True if password is not equal to username."""
    return p != u


def password_ok(p, u):
    """Return True only if both password checks pass."""
    return long_enough(p) and differs_from_username(p, u)


u = input("Username: ")
p = input("Password: ")

if password_ok(p, u):
    print("Password accepted.")
else:
    print("Password rejected.")