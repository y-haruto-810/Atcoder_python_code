n = int(input())
s = list(input() for _ in range(n))
count = 0
for i in s :
    if i == "bad" :
        count +=1
print(count)