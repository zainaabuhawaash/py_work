LINE = "09:02 FAILED user=Admin ip=192.0.2.7"


def get_time(line):
    return line[0:5]


def get_user(line):
    start = line.find("user=") + 5
    end = line.find(" ", start)
    user = line[start:end]
    user = user.lower()
    return user


def is_failed(line):
    return "FAILED" in line


def hide_first(user):
    return "*" + user[1:]


print(f"Time: {get_time(LINE)}")
print(f"User: {get_user(LINE)}")
print(f"Failed: {is_failed(LINE)}")
print(f"Hidden: {hide_first('admin')}")
print(f"Length: {len(LINE)}")