# ()の位置を間違えてWAになったコード
n = int(input())
t,a = map(int,input().split())
h = list(map(int,input().split()))
saisyo = 1000000 
titen = -1
for x in range(n) :
    if abs(a - t - h[x]*0.006) < saisyo :
        saisyo = abs(a - t - h[x]*0.006)
        titen = x 
print(titen+1)

# 正しいコード
n = int(input())
t,a = map(int,input().split())
h = list(map(int,input().split()))
saisyo = 1000000 
titen = -1
for x in range(n) :
    if abs(a - (t - h[x]*0.006)) < saisyo :
        saisyo = abs(a - (t - h[x]*0.006))
        titen = x 
print(titen+1)
