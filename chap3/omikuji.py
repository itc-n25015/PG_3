import random

def omikuji():
    r = random.randint(1, 10)

    if r == 1:
        print("大吉")
    elif r == 2 or r == 3:
        print("中吉")
    elif 4 <= r <= 7:
        print("小吉")
    elif r == 8 or r == 9:
        print("吉")
    else:
        print("凶")

omikuji()

