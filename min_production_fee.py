# import sys
# sys.stdin = open('min_production_fee.txt', 'r')


def permu(k, fee_sum):  # k는 제품 인덱스 (row)

    global min_fee

    if min_fee < fee_sum:   # 백트래킹 / 최소보다 값이 크면 return
        return

    if k == N:  # 다 돌았다면

        if min_fee > fee_sum:  # 합들 중 가장 최솟값을 min_free에 할당ㅎ기
            min_fee = fee_sum

    for i in range(N):  # i => 공장 인덱스 (col)
        if visited[i]:
            continue

        visited[i] = True
        permu(k+1, fee_sum + arr[k][i])
        visited[i] = False


T = int(input())
for tc in range(1, T+1):

    N = int(input())
    arr = [list(map(int, input().split())) for _ in range(N)]

    # print(arr)

    visited = [False] * N  # 세로줄 방문 표시
    # result[0] = 0        # 함수 바깥에서 정의를 하게 되면 0번 제품은 무조건 0번 공장에서만 만든다라고 못 박는 셈
    # visited[0] = True    # 하지만 (0,1)이나 (0,2)에서 만드는 게 더 가격이 저렴할 수 있음
    min_fee = 100*N

    # 함수
    permu(0, 0)

    print(f'#{tc} {min_fee}')

