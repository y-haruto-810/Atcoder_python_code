# ICPC2025国内予選B問題正解のコード
while True :
    n = int(input())
    if n == 0 :
        exit()
    s = input()
    count = 0
    for i in range(1,n+1) :
        if i-1 < n-i :
            if s[i-1] == s[-i] :
                count += 1
            else :
                print(s+s[count:])
                break
        else :
            print(s)
            break

# もっと簡単に解く方法（KMP法を使う）
while True:
    n = int(input())
    if n == 0:
        exit()
    s = input()

    # LPS配列（各位置での接頭辞・接尾辞の最大一致長）を格納するリスト
    lps = [0] * n
    length = 0  # 現在一致している長さ
    i = 1

    # 計算量 O(N) で LPS配列を構築する
    while i < n:
        if s[i] == s[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                # 一致しなかった場合、一つ前の一致長まで賢く戻る（ここがKMP法の肝！）
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1

    # lps[-1] には「文字列全体における、接頭辞と接尾辞の最大一致文字数」が入る
    max_match = lps[-1]
    
    # 答えの出力
    print(s + s[max_match:])
