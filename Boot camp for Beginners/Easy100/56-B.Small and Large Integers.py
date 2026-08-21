# 正解のコード
a,b,k = map(int,input().split())
afterprint = set()
if b-a+1 <= k :
    for i in range(a,b+1) :
        print(i)
    exit()
for i in range(a,a+k) :
    print(i)
    afterprint.add(i)
for j in range(b-k+1,b+1) :
    if j not in afterprint :
        print(j)
# 約６分半でAC

# 最初からsetに入れて出力するコード
a, b, k = map(int, input().split())
ans = set()
for i in range(a, min(a + k, b + 1)): # 前からK個（Bを超えない範囲）
    ans.add(i)
for j in range(max(b - k + 1, a), b + 1): # 後ろからK個（Aを下回らない範囲）
    ans.add(j)
for x in sorted(ans): # setは順序がバラバラなので出力する時にsortedで昇順に並べる
    print(x)
