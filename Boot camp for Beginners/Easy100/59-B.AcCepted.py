# ACしたコード
s = input()
if s[0] != "A" or s[1].isupper() or s[-1].isupper():
    print("WA")
    exit()
c_count = 0
for i in s[2:-1] :
    if i == "C" :
        c_count += 1
    elif i.isupper() :
        print("WA")
        exit()
if c_count != 1 :
    print("WA")
else :
    print("AC")
# 約１２分半でAC

# もっと短いコード
s = input()
# 1. 先頭が 'A' である
# 2. s[2:-1] の範囲に 'C' がちょうど1個ある
# 3. 文字列全体で、大文字がちょうど2個（AとC）しかない
if s[0] == 'A' and s[2:-1].count('C') == 1 and sum(c.isupper() for c in s) == 2:
    print("AC")
else:
    print("WA")
    