n,m = map(int, input().split())
a = []

for i in range(n) :
    p,l = map(int, input().split())
    if i <= m :
        a.append(p)
    else :
        if min(a) < p :
            a.append(p)
            a_min=min(a)
            a.remove(a_min) 