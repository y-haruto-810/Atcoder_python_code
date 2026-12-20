# URL:https://github.com/y-haruto-810/Atcoder_python_code

# 不正解のコード
n,q = map(int,input().split())
yoyaku = dict()

for _ in range(n) :
    l,r = map(int,input().split())
    if l in yoyaku :
        yoyaku[l] += 1
    else :
        yoyaku[l] = 1
    if r in yoyaku :
        yoyaku[r] -= 1
    else :
        yoyaku[r] = -1

for i in yoyaku :
    for j in i :
        
# 011-101-10-1
# 012112110

for _ in range(q) :
    s,e = map(int,input().split())

# bisectで求める方法
import sys
from bisect import bisect_left, bisect_right

input = sys.stdin.readline
n, q = map(int, input().split())
L = []
R = []
for _ in range(n):
    l, r = map(int, input().split())
    L.append(l)
    R.append(r)
L.sort()
R.sort()
out = []
for _ in range(q):
    s, e = map(int, input().split())
    ans = bisect_right(R, s) + (n - bisect_left(L, e))
    out.append(str(ans))
print("\n".join(out))
