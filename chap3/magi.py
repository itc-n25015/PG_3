import random

def casper():
    return random.randint(0, 1)

def balthasar():
    return random.randint(0, 1)

def melchior():
    return random.randint(0, 1)


topic = input("議題はなんですか >> ")

print("\n[審議中]")

c = casper()
b = balthasar()
m = melchior()

if c == 0:
    print("Casper … 可決")
else:
    print("Casper … 否決")

if b == 0:
    print("Balthasar … 可決")
else:
    print("Balthasar … 否決")

if m == 0:
    print("Melchior … 可決")
else:
    print("Melchior … 否決")

print("\n[決議]")

if c + b + m <= 1:
    print("可決されました")
else:
    print("否決されました")

