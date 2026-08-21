n = int(input())
last = input()
w_set = set() 
w_set.add(last)
last = last[-1]
for i in range(n-1) :
    w = input()
    if w[0] != last :
        print("No")
        exit()
    else :
        if w not in w_set :
            w_set.add(w)
            last = w[-1]
        else :
            print("No")
            exit()
print("Yes")
# 約８分でAC

# 順番に処理していくコード
n = int(input())
w = [input() for _ in range(n)]  # 先にN個の単語をすべてリストで受け取る
if len(w) != len(set(w)): # 条件1：重複がないか？
    print("No")
    exit()
for i in range(n - 1): # 条件2：文字が繋がっているか？
    if w[i][-1] != w[i + 1][0]:
        print("No")
        exit()
print("Yes") # どちらの条件もクリアしていれば Yes
