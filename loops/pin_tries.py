MAX= 3
_PIN = "2580"

tries = 0
access_granted = False

while tries < MAX:
    pin = input("PIN: ")
    tries += 1

    if pin == _PIN:
        print("Access granted")
        access_granted = True
        break

    tries_left = MAX - tries
    print(f"Wrong PIN Tries left: {tries_left}")

if not access_granted:
    print("Card blocked")