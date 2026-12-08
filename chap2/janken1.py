import random

win = 0
lose = 0
draw = 0

while True:
    print(f"勝ち：{win} 負け：{lose} あいこ：{draw}")

    while True:
        player = input("r(グー) p(パー) s(チョキ) q(終了) を入力してください：")

        if player == "q":
            break
        elif player == "r" or player == "p" or player == "s":
            break
        else:
            print("r、p、s、qのいずれかを入力してください")

    if player == "q":
        break

    print(f"あなたの手：{player}")

    com = random.choice(["r", "p", "s"])
    print(f"コンピュータの手：{com}")

    if player == com:
        print("あいこ！")
        draw += 1
    elif (player == "r" and com == "s") or \
         (player == "p" and com == "r") or \
         (player == "s" and com == "p"):
        print("あなたの勝ち！")
        win += 1
    else:
        print("あなたの負け！")
        lose += 1

print("ゲーム終了！")
print(f"勝ち：{win}回")
print(f"負け：{lose}回")
print(f"あいこ：{draw}回")

