import sys
sys.stdin = open('min_production_fee.txt', 'r')

# def f(cnt,prev):
#
#     if cnt == N:
#         print(*n_path)
#         return
#
#     for i in range(prev+1, len(path)):
#         n_path.append(path[i])
#         f(cnt+1, i)
#         n_path.pop()

def recur(row, col, cur_sum):

    global min_fee

    if min_fee >= cur_fee:
        return

    if row == N-1 and col == N-1:
        if min_fee >= cur_fee:
            min_fee = cur_fee

        return

    if row+1 < N:
        recur(row+1, col, cur_sum + arr[row+1][col])

    if col+1 < N:
        recur(row, col+1, cur_sum + arr[row][col+1])

T = int(input())
for tc in range(1, T+1):

    N = int(input())
    arr = [list(map(int, input().split())) for _ in range(N)]

    # print(arr)

    visited_r = [0] * N
    visited_c = [0] * N
    path = []
    n_path = []

    min_fee = 100*N
    cur_fee = 0

    # f(0,0,arr[0][0])

    for row in range(N):
        for col in range(N):
            path.append([row, col])

    # print(path)

    # f(0,-1)
    print(f'{tc} {min_fee}')

