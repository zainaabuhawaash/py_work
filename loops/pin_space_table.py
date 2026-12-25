GD = 10

for digits in range(4, 9):
    comb = 10 ** digits
    sec = comb// GD
    min = sec // 60
    days = sec // 86400
    print(f"{digits} digits: {comb} PINs, {min} minutes, {days} days")