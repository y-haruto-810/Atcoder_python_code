import sys
import io
sys.stdin = io.StringIO("""5
3 8 7 4 6
9
11 15 14 1 7 5 11 4 9
6
4 6 6 6 4 3
6
5 9 7 8 9 8
1
300
2
300 400
0
""")

while True :
    n = int(input())
    if n == 0 :
        exit()
    d = list(map(int,input().split()))
    num = d[0]
    suiryou = 0
    tamari = []
    min_deep = 1000
    deep_num = 0
    for i in range(1,n-1) :
        if num < d[i] :
            if (d[i] >= d[i+1]) :
                tamari.append(d[i])
                deep_num += 1
            else :
                if min_deep > d[i] :
                    min_deep = d[i]
                    deep_num = 0
                else :
                    deep_num += 1
                tamari.append(d[i])
        elif num == d[i]:
            tamari.append(d[i])
            deep_num += 1
        else :
            for j in tamari :
                suiryou += j - num 
            num = d[i]
            tamari = []
            min_deep = 1000
            deep_num = 0
    if num < d[n-1] :
        if min_deep != 1000 :
            if min_deep >= d[n-1] :
                num = d[n-1]
                for j in tamari :
                    suiryou += j - num 
            else :
                num = deep_num
                for j in tamari[:len(tamari)-num-1] :
                    suiryou += j - min_deep 
                if max(tamari) >= d[n-1] :
                    for j in tamari[len(tamari)-num-1:] :
                        suiryou += j - d[n-1] 
        else :
           for j in tamari :
                suiryou += j - num 
    else :
        for j in tamari :
            suiryou += j - num 
    print(suiryou)

