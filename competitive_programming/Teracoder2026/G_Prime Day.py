# WAのコード
y,m,d = map(int,input().split())
y = str(y)
m = str(m)
d = str(d)
ymd = y+m+d
ymd = int(ymd)
for j in range(ymd,21001232) :
    flag = True
    for i in range(2,4583) :
        if j % i != 0:
            pass
        else :
            flag = False
    if flag == True :
        print(j-ymd)
        exit()
        