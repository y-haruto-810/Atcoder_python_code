# 正解したコード（O(n)のコード）
a,b = map(int,input().split())
for i in range(1,1262) :
    if (i*0.08)//1 == a and (i*0.10)//1 == b :
        print(i)
        exit()
print(-1)
# 約９.75分でAC

# O(1)の計算方法
a, b = map(int, input().split())
# Aからわかる範囲の下限と上限（整数の割り算で計算）
# 切り上げは (分子 + 分母 - 1) // 分母 で計算できる
min_a = (100 * a + 8 - 1) // 8
max_a = (100 * (a + 1) - 1) // 8
# Bからわかる範囲の下限と上限
min_b = 10 * b
max_b = 10 * (b + 1) - 1
# 両方の条件を満たす範囲の、一番厳しい下限と上限
ans_min = max(min_a, min_b)
ans_max = min(max_a, max_b)
# 範囲が成立している（下限 <= 上限）なら、最小値を出力
if ans_min <= ans_max:
    print(ans_min)
else:
    print(-1)
