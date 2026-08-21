n,d = map(int,input().split())
x = [list(map(int, input().split())) for _ in range(n)]
total = 0
num = 0
for i in range(n,1,-1) :
    for j in range(i-1) :
        for k in range(d) :
            total += (x[i-1][k] - x[j][k])**2
        if (total ** 0.5) % 1 == 0 :
            num += 1
        total = 0
print(num)
# 約２０分でAC     

# わかりやすいコード
n,d = map(int,input().split())
x = [list(map(int, input().split())) for _ in range(n)]
total = 0
num = 0
for i in range(n):
    for j in range(i + 1, n):  # jは必ずiより後ろのものを選ぶ
        total = 0
        for k in range(d):
            total += (x[i][k] - x[j][k]) ** 2
        if (total ** 0.5) % 1 == 0: # 平方根が整数かどうかの判定
            num += 1
print(num)

# itertoolsを使ったコード
import itertools
n, d = map(int, input().split())
x = [list(map(int, input().split())) for _ in range(n)]
num = 0
for p1, p2 in itertools.combinations(x, 2): # xの中から2つの点(p1, p2)を選ぶ組み合わせを全通り試す
    total = 0
    for k in range(d):
        total += (p1[k] - p2[k]) ** 2
    if (total ** 0.5).is_integer(): # .is_integer()で整数かどうかを綺麗に判定できる
        num += 1
print(num)
