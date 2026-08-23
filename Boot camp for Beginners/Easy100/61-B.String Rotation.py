# ACしたコード
s = input()
t = input()
if s == t :
    print("Yes")
    exit()
for _ in range(len(s)-1) :
    s = s[-1] + s[:len(s)-1]
    if s == t :
        print("Yes")
        exit()
print("No")
# 約５分でAC

# ループを使わずに解くコード
s = input()
t = input()
if len(s) == len(t) and s in t + t: # 長さが同じで、tを2つ繋げた文字列の中にsが含まれていればTrue
    print("Yes")
else:
    print("No")
    