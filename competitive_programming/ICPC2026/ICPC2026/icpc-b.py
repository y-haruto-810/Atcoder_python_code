
while True :
    n,d=map(int,input().split())

    if n == 0 :
        exit()
    x = list(map(int,input().split()))
    cover=-1
    jihanki=0
    for i in range(n):
        if x[i]<=cover:
            continue
        jihanki+=1
        cover=x[i]+d*2
    print(jihanki)
