import sys
import io
sys.stdin = io.StringIO("""10 8 4 6
0 21 7 35
5 45 13 3
52 13 91 78
0 0 0 0
""")


flag = True
while True:
    a = list(map(int, input().split()))
    if a == [0, 0, 0, 0]:
        exit()
        
    while flag:
        # ★ 修正ポイント: 0をリストからすべて取り除く（これで a[0] が必ず最小の正の数になる）
        a = [x for x in a if x != 0]
        
        # 0を取り除いた結果、要素が1つだけならそれが答え
        if len(a) == 1:
            print(a[0])
            break
            
        a.sort()
        # a[0] が必ず最小値になるので、探すループは不要になります
        min_num = a[0] 
        
        # a[0] (最小値) はそのままにして、a[1] 以降から引く
        for j in range(1, len(a)):
            a[j] -= min_num
