n = int(input())
a = list(map(int,input().split()))
now = 1
kowasu = 0
if 1 not in a :
    print(-1)
    exit()
for i in range(len(a)) :
    if now != a[i] :
        kowasu += 1
    else :
        now += 1
print(kowasu)
# 約１０分半でAC

# スリムなコード
n = int(input())
a = list(map(int,input().split()))
now = 1
for x in a:
    if x == now:
        now += 1
if now == 1: # nowが1から増えていない＝1つも残せなかった場合
    print(-1)
else:
    print(n - (now - 1)) # 壊した数 ＝ 全体の数(n) - 残った数(now - 1)
    