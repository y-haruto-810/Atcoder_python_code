# URL:https://github.com/y-haruto-810/Atcoder_python_code

# 不正解のコード
n = int(input())
a = list(map(int, input().split()))
a_set = set(a)
for _ in range(100) :
    for i in range(len(a)) :
        if a[i] in a_set :
            a_set.remove(a[i])
        else :
            a[i] = 0
    a_set = set(a)
    if 0 in a_set :
        a_set.remove(0)
print(max(len(a_set)-1,1))

# 上の解法に近い正解のコード
import sys
input = sys.stdin.readline
n = int(input())
# 0始まりの番号にそろえる（人0〜n-1、プレゼント0〜n-1）
a = [int(x) - 1 for x in input().split()]
# indeg[x] = プレゼント x を希望している人数
indeg = [0] * n
for x in a:
    indeg[x] += 1
# 最初から誰にも希望されていない人をスタックに入れる
stack = [i for i in range(n) if indeg[i] == 0]
ans = n
while stack:
    i = stack.pop()      # 人 i を取り除く（自分のプレゼントを持ち帰る）
    ans -= 1
    target = a[i]        # 人 i が希望していたプレゼント
    indeg[target] -= 1   # 希望者が1人減る
    if indeg[target] == 0:
        stack.append(target)  # 0人になったら次は target を取り除く
print(ans)

# 矢印を結んでループして解く正解のコード
N = int(input())
P = [int(s) - 1 for s in input().split()]
for _ in range(20):
    P = [P[x] for x in P]
print(len(set(P)))
