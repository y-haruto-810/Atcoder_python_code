

while True:
    n = int(input())
    if n == 0 :
        exit()
    a = list(map(int, input().split()))
    num = 0
    for i in a :
        if num < i :
            num = i
    print(num)
