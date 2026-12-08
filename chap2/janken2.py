import random

human_point = 0
com_point = 0

human_finger = 18
com_finger = 18

hands = ["r", "p", "s"]

finger = {
    "r": 0,
    "p": 5,
    "s": 2
}

name = {
    "r": "グー",
    "p": "パー",
    "s": "チョキ"
}

for i in range(1, 11):

    print(f"\n--- {i}回目 ---")
    print(f"あなたの残りの指：{human_finger}本")
    print(f"コンピュータの残りの指：{com_finger}本")

    while True:
        player = input("r(グー) p(パー) s(チョキ) q(終了)：")

        if player == "q":
            human_point -= 1
            break
        elif player not in hands:
            print("正しく入力してください")
        elif finger[player] > human_finger:
            print("残りの指が足りません")
        else:
            break

    if player == "q":
        break

    # コンピュータの手を決める
    available = []

    for hand in hands:
        if finger[hand] <= com_finger:
            available.append(hand)

    com = random.choice(available)

    # 出した手を表示
    print("あなたの手：", name[player])
    print("コンピュータの手：", name[com])

    # 使用した指を減らす
    human_finger -= finger[player]
    com_finger -= finger[com]

    # 6回目と10回目は2点
    if i == 6 or i == 10:
        point = 2
    else:
        point = 1

    # 勝敗判定
    if player == com:
        print("あいこ！")

    elif (player == "r" and com == "s") or \
         (player == "p" and com == "r") or \
         (player == "s" and com == "p"):
        print("あなたの勝ち！")
        human_point += point

    else:
        print("コンピュータの勝ち！")
        com_point += point

    print(f"あなたの獲得ポイント：{human_point}")
    print(f"コンピュータの獲得ポイント：{com_point}")

# 最終得点を計算
human_total = human_point - human_finger
com_total = com_point - com_finger

print("\n===== ゲーム終了 =====")
print(f"あなたの獲得ポイント：{human_point}")
print(f"コンピュータの獲得ポイント：{com_point}")

print(f"あなたの残りの指：{human_finger}本")
print(f"コンピュータの残りの指：{com_finger}本")

print("\n===== 最終得点 =====")
print(f"あなた：{human_total}点")
print(f"コンピュータ：{com_total}点")

if human_total > com_total:
    print("あなたの勝ち！")
elif human_total < com_total:
    print("コンピュータの勝ち！")
else:
    print("引き分け！")

