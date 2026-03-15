import sys
sys.stdin = open("janghoons_high_shelf.txt", "r")

def recur(idx,cur_sum):

    global min_ans

    if cur_sum >= B + min_ans:
        return

    if idx == N:
        if cur_sum >= B:
            min_ans = min(min_ans, cur_sum - B)
        return

    recur(idx + 1, cur_sum + H_list[idx])

    recur(idx + 1, cur_sum)

T = int(input())
for tc in range(1, T+1):

    N, B = map(int, input().split())
    H_list = list(map(int, input().split()))
    S = sum(H_list)

    # print(N, B)
    # print(H_list)
    # print(S)

    path = []
    min_ans = S

    # 직원들 최소 1명부터 N명까지 뽑아서 더한 값들 중 B보다 크면서 가장 낮은 값을 구해야 함
    # 그리고 그 합은 S를 넘지 못함

    # 그러면 각 요소들을 1,2,3,...개씩 뽑아서 더할 수 있는 경우의 수 중 우선 B이상인 것만 어떤 리스트에 담아두고?
    # 그중에서도 가장 작은 값을 찾아서, abs(그 값 - B)를 구하면 되지 않을까 흠

    # 부분집합 중에 중복 안 되는 거로 뽑고 그때마다 합을 확인하기

    recur(0, 0)

    print(f'#{tc} {min_ans}')
