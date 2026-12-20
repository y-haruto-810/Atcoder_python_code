

while True:
    n=int(input())
    count=0
    if n==0:
        break
    a=list(map(int,input().split()))
    for i in range(1,n-1,1):
        if a[i]>a[i+1] and a[i]>a[i-1]:
            count+=1

    print(count)
    