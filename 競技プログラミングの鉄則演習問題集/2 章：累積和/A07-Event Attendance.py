# TLEになったコード
d = int(input())
n = int(input())
people = [0] * d
for i in range(n) :
    l,r = map(int,input().split())
    for j in range(l-1,r) :
        people[j] += 1
for k in range(d) :
    print(people[k])

# 正解のコード
d = int(input())
n = int(input())
zougen = [0] * (d+1)
for _ in range(n) :
    l,r = map(int,input().split())
    zougen[l-1] += 1
    zougen[r] -= 1
zenjitu = 0
for i in zougen[:d] :
    print(zenjitu+i)
    zenjitu = zenjitu+i

# accumulateを使用したコード
from itertools import accumulate
d = int(input())
n = int(input())
sanka = [0] * (d + 1)
for _ in range(n):
    l, r = map(int, input().split())
    sanka[l-1] += 1
    sanka[r] -= 1
# accumulate で sanka の累積和を計算し、先頭から d 個分を出力する
# 累積和を計算して普通のリストに変換してからでないと切り取れないから外にスライスが来ている
print(*list(accumulate(sanka))[:d], sep="\n")
