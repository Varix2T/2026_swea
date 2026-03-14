# import sys
# sys.stdin = open("binary_searching.txt", "r")

def binary_search(target):

    left = 0
    right = N-1
    # '양쪽 구간을 번갈아 선택'이라는 문구가 있으므로
    direction = 0  # 초기: 0, 왼쪽: -1, 오른쪽: 1

    while left <= right:

        mid = (left+right) // 2

        if A[mid] == target:
            return 1

        if target < A[mid]:
            # 이번에 왼쪽으로 가야 하는데, 저번에도 왼쪽이었다면 오답
            if direction == -1:
                return 0
            right = mid - 1  # right -= 1로 쓰는 실수를...
            direction = -1

        else:
            if direction == 1:
                return 0
            left = mid + 1
            direction = 1

    return 0



T = int(input())
for tc in range(1, T+1):

    N, M = map(int, input().split())
    A = list(map(int, input().split()))
    B = list(map(int, input().split()))
    # 반드시 정렬 필요
    A.sort()

    cnt = 0
    for m in range(M):
        cnt += binary_search(B[m])

    print(f'#{tc} {cnt}')

