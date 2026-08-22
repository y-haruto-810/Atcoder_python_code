# WAになるかもしれなかったコード
n = int(input())
l = list(map(int,input().split()))
saisyo = 1000000
hidari = 0
migi = sum(l)
for i in range(n) :
    hidari += l[i]
    migi -= l[i]
    if saisyo > abs(hidari - migi) :
        saisyo = abs(hidari - migi)
print(saisyo)

# WAになるかもしれなかったコード
n = int(input())
l = list(map(int,input().split()))
saisyo = float('inf') # 考えうる最大値より大きい値（無限大）で初期化する
hidari = 0
migi = sum(l)
for i in range(n - 1): # 切れ込みの数は N-1 箇所なので、range(n - 1) にする
    hidari += l[i]
    migi -= l[i]
    if saisyo > abs(hidari - migi): # ここはmin()を使うとよりスッキリ書くことができる
        saisyo = abs(hidari - migi) # saisyo = min(saisyo, abs(hidari - migi))
print(saisyo)
