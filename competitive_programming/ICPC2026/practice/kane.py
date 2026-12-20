import sys
import io
sys.stdin = io.StringIO("""5
100 50 200 120 60
4
120 240 180 1
0
""")

while True :
    n = int(input())
    kane = 0
    if n == 0 :
        exit()
    a = list(map(int,input().split()))
    for i in a :
        if i+kane <= 300 :
            kane += i
    print(kane)
    