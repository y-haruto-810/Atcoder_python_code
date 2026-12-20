# URL:https://github.com/y-haruto-810/Atcoder_python_code

# 37分25秒でAC（WA2回であるから記録は47分25秒）
a,b = map(int,input().split())
if a*2 <= b :
    print(-1)
    exit()
for i in range(1,10000000) :
    if 2*a*(1-(0.5**i)) >= b :
        print(i)
        exit()
print(-1)

# WAになったコード
a,b = map(int,input().split())
mae = a
count = 0
hara = 0
if a*2 <= b :
    print(-1)
    exit()
for i in range(10000000) :
    count += 1 
    hara += mae
    mae /= 2
    if hara >= b :
        print(count)
        exit()
print(-1)

# 効率的なコード
a, b = map(int, input().split())
if a * 2 <= b:
    print(-1)
    exit()
hara = 0
pan = a
goal = b
for i in range(1, 100):
    hara = hara * 2 + pan  # 満足度を足す（整数）
    if hara >= goal:       # 目標と比べる（整数）
        print(i)
        exit()
    goal *= 2              # 次のターンに向けて目標を2倍にする
