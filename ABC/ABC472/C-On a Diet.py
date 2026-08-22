n,m,k = map(int,input().split())
a = list(map(int,input().split()))
karori = 0
tabetahi = set()

for i in range(n) :
    if k >= karori + a[i] :
        karori += a[i]
        print("Yes")
        tabetahi.add(i+1)
    else :
        print("No")
    if i+2-m in tabetahi :
        karori -= a[i+1-m]
        