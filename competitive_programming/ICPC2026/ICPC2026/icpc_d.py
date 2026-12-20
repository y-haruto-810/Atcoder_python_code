import sys
import io
sys.stdin = io.StringIO("""3 1
2 4
2 5
2 6
2 7
2 8
2 9
0 0
""")

while True :
    s,k=map(int,input().split())
    if s == 0 and k==0:
        exit()
    ans=0
    c=0
    k1=0
    p=2*s-1
    f=0
    for i in range(s):
        c=c+1
        if k<=k1+p:
            break
        k1=k1+p
        p=p-2
    f=0
    c2=1
    p=s*2
    if i==s-1:
        f=1
    while k>=k1+p:
        k1=k1+p
        c2+=1
    if k-k1==1:
        ans=s
    else:
        if f==1:
            if (k-k1)%2==0:
                ans=s+c2
            else:
                ans=(k-k1-1)//2
        else:
            if (k-k1)%2!=0:
                ans=c
            else:
                ans=(k-k1)//2
    print(ans)
