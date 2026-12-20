# WAのコード
n,m = map(int,input().split())
a = list(map(int,input().split()))
ruiseki_m = dict()
ruikei = 0
for i in a[:m] :
    ruikei += i
ruiseki_m[0] = ruikei
leftside = 0
for j in a[m:] :
    ruikei -= a[leftside]
    ruikei += j
    ruiseki_m[leftside+1] = ruikei
    leftside += 1
maxnotu = 0
rui_m = ruiseki_m.copy()
a,b = max(ruiseki_m)
del rui_m[a]
c,d = max(ruiseki_m)
if abs(a-c) > 4 :
    print(b+d)
for k in range(n-9) :
    if maxnotu < (ruiseki_m[k]+ruiseki_m[k+4]) :
        maxnotu = ruiseki_m[k]+ruiseki_m[k+4]
print(max(b+d,maxnotu))
