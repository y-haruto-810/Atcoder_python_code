# WAのコード
n,q = map(int,input().split())
a = list(map(int,input().split()))
kisu = []
rui = 0
for i in range((n-1)//2) :
    rui += a[i*2]
    kisu.append(rui)
rui = 0
gusu = []
for i in range(1,(n-1)//2+2) :
    rui += a[i*2-1]
    gusu.append(rui)
for i in range(q) :
    l,r = map(int,input().split())
    gusu[(r-1)//2] - gusu[(r-1)//2-(q-1)//2]
