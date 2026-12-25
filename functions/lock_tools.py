def is_locked(f, m=3):
    """Return True if failed attempts reach or exceed max tries."""
    return f >= m


def tries_left(f, m=3):
    """Return remaining tries before lockout, or 0 if already locked."""
    if is_locked(f, m):
        return 0
    return m - f


def status(f):
    """Return 'locked' or 'active (N tries left)' based on failed attempts."""
    if is_locked(f):
        return "locked"
    return f"active ({tries_left(f)} tries left)"


print(is_locked(2))
print(is_locked(3))
print(is_locked(3, 5))
print(tries_left(1))
print(tries_left(7))
print(status(1))
print(status(4))