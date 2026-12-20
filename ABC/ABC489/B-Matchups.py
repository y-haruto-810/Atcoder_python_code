# URL:https://github.com/y-haruto-810/Atcoder_python_code

# 17分57秒でAC
n,m = map(int,input().split())
ab = list()
count = 0
for _ in range(m) :
    a,b = map(int,input().split())
    if ((a,b) in ab) or ((b,a) in ab) :
        pass
    else :
        ab.append((a,b))
        count += 1
print(count)

# 効率の良いコード
n, m = map(int, input().split())
matchups = set()
for _ in range(m):
    a, b = map(int, input().split())
    if a > b:
        a, b = b, a
    matchups.add((a, b))
print(len(matchups))
