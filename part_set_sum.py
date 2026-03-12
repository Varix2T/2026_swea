# import sys
# sys.stdin = open("part_set_sum.txt", "r")

def recur(idx, prev):

    global cnt

    if idx == N:
        if sum(subset) == K:
            cnt += 1
        return

    for i in range(prev+1, 12):
        subset.append(list_A[i])
        recur(idx+1, i)
        subset.pop()


T = int(input())
for tc in range(1, T+1):

    N, K = map(int, input().split())

    A = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12}

    list_A = list(A)
    subset = []
    cnt = 0

    recur(0, -1)

    print(f'#{tc} {cnt}')



