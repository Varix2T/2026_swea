import sys
sys.stdin = open("hiking_way.txt", "r")

def recur(row, col, cut_cnt, path_len):

    global result
    visited[row][col] = True
    result = max(result, path_len)

    for dr, dc in [(0,1),(1,0),(-1, 0), (0,-1)]:
        newr = row + dr
        newc = col + dc
        if 0<=newr<N and 0<=newc<N and not visited[newr][newc]:
            if arr[row][col] > arr[newr][newc]:
                recur(newr, newc, cut_cnt, path_len + 1)
            elif cut_cnt == 0 and arr[newr][newc] - K < arr[row][col]:
                temp = arr[newr][newc]
                arr[newr][newc] = arr[row][col] - 1
                recur(newr, newc, 1, path_len + 1)
                arr[newr][newc] = temp

    visited[row][col] = False

T = int(input())
for tc in range(1, T+1):

    N, K = map(int, input().split())
    arr = [list(map(int, input().split())) for _ in range(N)]

    # print(arr)

    maxv = max(map(max, arr))
    # print(maxv)'
    visited = [[False] * N for _ in range(N)]
    result = 0

    for row in range(N):
        for col in range(N):
            if arr[row][col] == maxv:
                recur(row, col, 0, 1)

    print(f'#{tc} {result}')