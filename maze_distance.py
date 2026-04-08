from collections import deque
def get_path(st, ed):

    q = deque()
    q.append((st[0], st[1], []))
    visited = [[0]*N for _ in range(N)]
    visited[st[0]][st[1]] = 1

    while q:
        row, col, path = q.popleft()
        for dr, dc, d in [(0,-1, 'L'),(0,1,'R'),(1,0,'D'),(-1, 0, 'U')]:
            newR, newC = row + dr, col + dc

            if newR == ed[0] and newC == ed[1]:
                return path
            if 0<=newR<N and 0<=newC<N:
                if visited[newR][newC]:
                    continue

                if arr[newR][newC] in ['0','2', '3']:
                    q.append((newR, newC, path + [(newR, newC, d)]))
                    visited[newR][newC] = visited[row][col] + 1

    return []

T = int(input())
for tc in range(1, T+1):
    N = int(input())
    arr = [input().strip() for _ in range(N)]