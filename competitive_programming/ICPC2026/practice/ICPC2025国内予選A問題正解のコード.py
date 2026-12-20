# ICPC2025国内予選A問題正解のコード
while True :
    n = int(input())
    if n == 0 :
        exit() #breakでも良い
    count = 0
    for i in range(1,n+1) :
        for j in range(1,n+1) :
            count += i * j 
    print(count)
# (n*(n+1)//2)**2の計算でさらに簡単に解ける
