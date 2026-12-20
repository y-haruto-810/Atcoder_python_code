n = int(input())
s = input()
s_list = list(s)
if s_list[0] == "T":
    now = "T"
else :
    now = "F"
for i in range(n-2) :
    if i % 2 == 1 :
        continue
    elif s_list[i+1] == "|" :
        if now or s_list[i+2] == "T" :
            now = "T"
        else :
            now = "F"
    elif s_list[i+1] == "&" :
        if now == s_list[i+2] == "T"  :
            now = "T"
        else :
            now = "F"
print(now)
