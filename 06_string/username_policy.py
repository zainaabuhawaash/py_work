MIN=   3
MAX = 12


def clean(username):
    return username.strip().lower()


def bad_character(username):
    for ch in username:
        if not (ch.isalnum() or ch == "_"):
            return ch
    return ""


def policy_problem(username):
    if len(username) < MIN or len(username) > MAX:
        return f"length must be {MIN} to {MAX}."
    if not username[0].isalpha():
        return "it must start with a letter."
    bad = bad_character(username)
    if bad != "":
        return f"the character {bad} is not allowed."
    return ""


def main():
    raw = input("New username: ")
    cleaned = clean(raw)
    problem = policy_problem(cleaned)
    if problem == "":
        print(f"Accepted [{cleaned}].")
    else:
        print(f"Rejected [{cleaned}]: {problem}")


if __name__ == "__main__":
    main()