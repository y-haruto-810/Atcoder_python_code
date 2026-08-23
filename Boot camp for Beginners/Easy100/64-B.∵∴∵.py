# ACしたコード
o = input()
e = input()
if len(o) == len(e) :
    for i in range(len(o)) :
        print(o[i],end="")
        print(e[i],end="")
else :
    for i in range(len(e)) :
            print(o[i],end="")
            print(e[i],end="")
    print(o[-1])
# 約４分でAC

# zip関数を利用したコード
o = input()
e = input() 
for c1, c2 in zip(o, e): # zipを使ってoとeから1文字ずつ同時に取り出す
    print(c1 + c2, end="")
if len(o) > len(e): # oの方が1文字長い場合だけ、最後にoの末尾を出力
    print(o[-1])
else:
    print() # 最後の改行用（なくてもACにはなる）
    