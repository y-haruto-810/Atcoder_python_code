# WAのコード
h,w,q = map(int,input().split())
s = list()
for i in range(h) :
    s_str = input()
    for j in s_str :
        s[i].append(j)
for _ in range(q):
    num,basyo = map(int,input().split())
    if num == 1 :
        for k in range(h) :
            if s[k][basyo-1] == "#" :
                s[k][basyo-1] = "."
            else :
                s[k][basyo-1] = "#"
    else :
        for k in range(h) :
            if s[basyo-1][k] == "#" :
                s[k][basyo-1] = "."
            else :
                s[k][basyo-1] = "#"
    count = 0
    a = 0
    for o in s[a] :
        o = "."
        count += 1
    print()
