# 正解のコード
n = int(input())
b = list(map(int,input().split()))
a = []
a_num = 0
a.append(b[0])
for i in range(n-2) :
    if b[i] > b[i+1] :
        a.append(b[i+1])
    else :
        a.append(b[i])
a.append(b[-1])  
a_num = sum(a)
print(a_num)
# 約２６分でAC

# わかりやすいコード
n = int(input())
b = list(map(int, input().split()))
ans = b[0] + b[-1] # Aの最初と最後は、Bの最初と最後と同じになる
for i in range(n - 2): # 中間の要素は、隣り合うBの要素の「小さい方」を足していく
    ans += min(b[i], b[i + 1])
print(ans)
