

while True :
    n = int(input())
    if n == 0 :
        exit()
    c = list(map(int,input().split()))
    max_num = 0
    for i in c :
        if i == 2 :
            max_num = 2
            print(2)
            break
        else :
            if i == 1 :
                max_num = 14
            elif max_num < i :
                max_num = i
    if max_num != 2 :
        if max_num == 14 :
            print(1)
        else :
            print(max_num)
                
