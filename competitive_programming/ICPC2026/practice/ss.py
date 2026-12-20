

while True:
    n=int(input())
    if n==0:
        exit()
    a=list(map(int,input().split()))
    sa=100000
    num=0
    for i in range(n):
        if sa>abs(2023-a[i]):
            sa=abs(2023-a[i])
            num=i+1
    print(num)
