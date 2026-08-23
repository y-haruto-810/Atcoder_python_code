# ACしたコード
s = input()
start = 1000000
finish = 0
for i in range(len(s)) :
    if "A" == s[i] :
        start = min(i+1,start)
    if "Z" == s[i] :
        finish = max(i+1,finish)
print(finish-start+1)
# 約８分でAC

# 文字列メソッドを使ったコード
s = input()
start = s.find("A") # 左から探して最初の "A" のインデックス(0始まり)を取得
finish = s.rfind("Z") # 右から探して最初の(＝一番最後の) "Z" のインデックスを取得
print(finish - start + 1)
