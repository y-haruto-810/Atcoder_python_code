n = int(input())
s = input()
s_list = list(s)
total = 0 
while s_list != [] :
    if len(s_list) >= 4 :
        if s_list[0] == 'T' and s_list[1] == 'E' and s_list[2] == 'R' and s_list[3] == 'A':
            total += 30
            del s_list[0:4]  
            continue
    if len(s_list) >= 3 :
        if (s_list[0] == 'T' and s_list[1] == 'E' and s_list[2] == 'R') or (s_list[0] == 'E' and s_list[1] == 'R' and s_list[2] == 'A'):
            total += 10
            del s_list[0:3] 
            continue
    if len(s_list) >= 2 :
        if(s_list[0] == 'T' and s_list[1] == 'E') or (s_list[0] == 'E' and s_list[1] == 'R') or (s_list[0] == 'R' and s_list[1] == 'A') :
            total += 3
            del s_list[0:2] 
            continue
    if s_list[0] == 'T' or 'E' or 'R' or 'A' :
        total += 1
        del s_list[0] 
        continue
    else :
        del s_list[0]
        continue
print(total)