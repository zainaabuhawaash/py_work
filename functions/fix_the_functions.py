# fix_the_functions.py

def print_header():
    """Display the report header."""
    print("=" * 30)
    print("LOGIN REPORT")
    print("=" * 30)


def lock_minutes(failed, minutes=15):
    """Return failed * minutes if failed >= 3, else 0."""
    if failed >= 3:
        total = failed * minutes
        return total  # Semantic bug: return the calculated total.
    return 0


def login_line(username, failed):
    """Return one line of the report."""
    minutes = lock_minutes(failed)
    return f"{username}: {failed} failed, locked {minutes} min"


# Runtime bug: Call the function after defining it.
print_header()

# Runtime bug: Use the correct parameter name username.
print(login_line(username="sara", failed=4))

# Semantic bug: Print the returned result.
print(login_line("omar", 1))