import re
import sys

with open(sys.argv[1]) as f:
    start = f.read().strip()


def increment(password):
    chars = list(password)
    for i in range(len(chars) - 1, -1, -1):
        if chars[i] == "z":
            chars[i] = "a"
        else:
            chars[i] = chr(ord(chars[i]) + 1)
            break
    return "".join(chars)


def valid(password):
    if re.search(r"[iol]", password):
        return False
    if not any(
        ord(password[i + 1]) == ord(password[i]) + 1
        and ord(password[i + 2]) == ord(password[i]) + 2
        for i in range(len(password) - 2)
    ):
        return False
    return len(re.findall(r"(.)\1", password)) >= 2


password = "cqjxxyzz"
while True:
    password = increment(password)
    if valid(password):
        print(password)
        break
