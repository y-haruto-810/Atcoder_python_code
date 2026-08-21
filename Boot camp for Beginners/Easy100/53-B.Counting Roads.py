n,m = map(int,input().split())
douro = [0] * n
for _ in range(m) :
    a,b = map(int,input().split())
    douro[a-1] += 1 
    douro[b-1] += 1 
for i in douro :
    print(i)
# 約６分半でAC
