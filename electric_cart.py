# import sys
# sys.stdin = open("electric_cart.txt", "r")


def permu(k):

    if k == N:

        global min_sum
        fin_sum = 0

        for i in range(1, N):
            fin = result+[0]
            # print(fin)

            for f in range(len(fin)-1):
                fin_sum += arr[fin[f]][fin[f+1]]

            if min_sum > fin_sum:
                min_sum = fin_sum

                return

    for i in range(N):
        if visited[i]:
            continue

        result[k] = i
        visited[i] = True
        permu(k + 1)
        visited[i] = False


T = int(input())
for tc in range(1, T + 1):
    N = int(input())
    arr = [list(map(int, input().split())) for _ in range(N)]
    # print(arr)


    result = [-1] * N
    visited = [False] * N

    result[0] = 0
    visited[0] = True
    min_sum = 100 * N  # 함수 밖에서 값을 정의하고 함수 안에서 global을 사용하여 호출하여야 아래와 같이 값 추출 가능
    permu(1)
    print(f'#{tc} {min_sum}')


