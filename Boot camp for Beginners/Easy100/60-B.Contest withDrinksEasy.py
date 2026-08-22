n = int(input())
t = list(map(int,input().split()))
t_sum = sum(t)
m = int(input())
for _ in range(m) :
    p,x = map(int,input().split())
    print(t_sum - (t[p-1]-x))
# 約６分でAC
