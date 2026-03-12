# import sys
# sys.stdin = open("min_sum.txt", "r")


def recur(row, col, cur_sum):

    global min_result

    if cur_sum >= min_result:
        return

    if row == N-1 and col == N-1:
        if cur_sum < min_result:
            min_result = cur_sum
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

    cur_sum = 0
    min_result = 10 * 2 * N

    recur(0, 0, arr[0][0])
    print(f'#{tc} {min_result}')