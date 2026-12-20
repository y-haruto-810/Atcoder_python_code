n = int(input())
test_d = {}  # キー: 回答文字列 a, 値: [点数 s, 学生証番号]

for student_id in range(1, n + 1):
    s_str, a = input().split()
    s = int(s_str)
    
    if a in test_d:
        # 2人目以降（不正行為）は点数を -1 にして無効化（キーは消さない！）
        test_d[a][0] = -1
    else:
        # 初めて出た回答なら [点数, 学生証番号] を記録
        test_d[a] = [s, student_id]

# 不正をしていない（点数が 0 以上の）人の最高点を求める
max_point = -1
for s, student_id in test_d.values():
    if s > max_point:
        max_point = s

# 最高点を取った学生証番号を集める
winners = []
if max_point != -1:
    for s, student_id in test_d.values():
        if s == max_point:
            winners.append(student_id)

# 学生証番号の昇順に並べ替えて出力
winners.sort()
print(len(winners))
for w in winners:
    print(w)
