import random

score = 5
count = 10

while True:
    r = random.randint(1, 10)

    for i in range(count):
        n = int(input("1〜10の数を入力してください（終了は0）："))

        if n == 0:
            break

        if n == r:
            print("当たり！")
            score += 10
            count -= 1
            break
        else:
            print("残念！")
            score -= 1

    if n == 0:
        break

    if count == 0:
        print("パーフェクト達成！")
        score += 100
        break

print(f"ゲーム終了！スコアは{score}点です")

