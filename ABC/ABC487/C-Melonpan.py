# URL:https://github.com/y-haruto-810/Atcoder_python_code

# 56分15秒でAC
from collections import deque

n = int(input())
grid = [list(map(int, input().split())) for _ in range(n)]
sx, sy = 0,0

inf = int(1e9)
q = deque()
q.append((sx, sy))
dist = [[inf for _ in range (n)] for _ in range(n)]
dist[sy][sx] = 0

flag = True
while q :
    x, y = q.popleft()
    for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)] :
        nx, ny = x + dx, y + dy
        if nx < 0 or nx > n-1 or ny < 0 or ny > n-1 :
            continue
        if dist[ny][nx] != inf :
            continue
        if dist[y][x] % 2 == 0 :
            if not grid[ny][nx] < grid[y][x] :
                continue
        else :
            if not grid[ny][nx] > grid[y][x] :
                continue
        dist[ny][nx] = dist[y][x] + 1
        q.append((nx, ny))
        flag = False

if flag :
    print(-1)
    exit()
if dist[n-1][n-1]+1 <= n*n-1 :
    print(dist[n-1][n-1]+1)
else :
    print(-1)
