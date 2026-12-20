# 約9分でAC
h = int(input())
r = input()
before_count = 0
now_count = 0
total = 0
for naka in r :
    if naka == "." :
        before_count += 1
for i in range(h-1) :
    r = input()
    for naka in r :
        if naka == "." :
            now_count += 1
    if before_count == 1 and now_count == 1 :
        total += 1
    before_count = now_count
    now_count = 0
print(total)
