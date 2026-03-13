import sys
sys.stdin = open("part_set_sum.txt", "r")

# {1, 4, 2} {2, 1, 4}를 별개를 봄
# def recur(cnt):
#
#     if cnt == N:
#         print(*path)
#         return
#
#     for i in range(12):
#         if visited[i]:
#             continue
#         else:
#             visited[i] = 1
#             path.append(A[i])
#             recur(cnt + 1)
#             path.pop()
#             visited[i] = 0

def recur2(idx, prev, cur_sum):

    global cnt

    if cur_sum > K:  # 백트래킹 추가
        return

    if idx == N:
        if cur_sum == K:
            cnt += 1
        return

    for i in range(prev+1, 12):
        subset.append(A[i])
        recur2(idx+1, i, cur_sum + A[i])  # prev는 이전에 보았던 인덱스 번호의 값은 보지 않을 거라서
        subset.pop()


T = int(input())
for tc in range(1, T+1):

    N, K = map(int, input().split())

    A = []

    for i in range(1, 13):
        A.append(i)

    # print(A)

    # A에서 N개의 원소를 넣은 조합을 담을 리스트
    subset = []
    # subset 들 중에서 각 원소의 합이 K가 되는 경우의 수
    cnt = 0


    # 함수 작동
    # recur2(0, -1, 0)
    # 0부터 시작해버리면 A[0]의 값은 안 보고 가게 됨: 따라서 -1로 쓰기
    # (0, 1, 0) 뒤에 cur_sum 자리에 0을 넣어서 sum 내장함수를 쓰지 않고 도합을 구할 수 있음


    # ==========================================================

    # 비트 연산자로 푸는 방법 / subset 사용하지 않음

    for i in range(1 << 12):  # 2**12개의 모든 부분집합 검사
        cur_sum = 0
        # 원소의 개수가 N이 될 때를 확인하기 위한 변수 설정
        element_cnt = 0
        for j in range(12):
            # i의 j번째 비트가 1인지를 확인 / j번째 원소가 부분집합에 포함되어 있는지 확인
            if i & (1 << j):
                cur_sum += A[j]
                element_cnt += 1

        if element_cnt == N and cur_sum == K:
            cnt += 1


    print(f'#{tc} {cnt}')