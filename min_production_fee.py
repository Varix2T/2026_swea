import sys
sys.stdin = open('min_production_fee.txt', 'r')

def permu(k):

    if k == N:
        global min_fee
        fee_sum = 0

        for i in range(1, N):
            fin = result + [0]
            print(fin)

            for f in range(1, len(fin)-1):
                fee_sum += arr[fin[f]][fin[f+1]]

            if min_fee > fee_sum:
                min_fee = fee_sum

                return

    for i in range(N):
        if visited[i]:
            continue

        visited[i] = True
        result[k] = i
        permu(k+1)
        visited[i] = False


T = int(input())
for tc in range(1, T+1):

    N = int(input())
    arr = [list(map(int, input().split())) for _ in range(N)]

    # print(arr)

    visited = [False] * N
    result = [-1] * N

    result[0] = 0
    visited[0] = True
    min_fee = 100*N

    # 함수
    permu(1)

    print(f'#{tc} {min_fee}')

