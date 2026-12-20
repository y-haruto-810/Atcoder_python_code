import sys
import io
sys.stdin = io.StringIO("""4 8
1 2 3 4
2 10
15 3
3 14
6 7 13
5 1000000000000000000
8 15 1 8 999999999999999994
2 3
1 4
0 0
""")

while True :
    n,m = map(int,input().split())
    if n == 0 and m == 0:
        exit()
    a = list(map(int,input().split()))
    a = set(a)
    yasumi = 0
    for i in a :
        if i <= m :
            if i % 7 != 6 and i % 7 != 0 :
                yasumi += 1
    if m%7 == 6 :
        yasumi += 1
    yasumi += (m//7)*2
    print(m-yasumi)
    