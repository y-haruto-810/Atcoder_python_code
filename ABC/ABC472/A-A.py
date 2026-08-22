# 正解のコード
s = input()
moji = ""
for i in s:
    if i != "A" :
        moji = moji + "."
    else :
        moji = moji + "A"
print(moji)

# もっと短いコード
s = input() # 'A' なら 'A'、そうでないなら '.' をリストにして、""（空文字）で連結する
print("".join(['A' if i == 'A' else '.' for i in s]))
