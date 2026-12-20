# 約8分でAC
n = int(input())
count = 0
total = 0
for i in range(n):
    c,g = input().split()
    if g == "D" :
        g = 0
    elif g == "C" :
        g = 1
    elif g == "B" :
        g = 2
    elif g == "A" :
        g = 3
    elif g == "S" :
        g = 4
    count += int(c)
    total += int(c)*g
print(total/count)
