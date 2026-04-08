import sys
sys.stdin = open("calculation.txt", "r")

from collections import deque

def my_cal(n, m):

    q = deque([n])

    while q:
        cur = q.popleft()

        if cur == m:
            return visited[cur]

        for new in (cur+1, cur-1, cur*2, cur-10):

            if 1 <= new <= max_cal and visited[new] == 0:
                visited[new] = visited[cur]+1
                q.append(new)


T = int(input())
for tc in range(1, T+1):

    N, M = map(int, input().split())

    visited = [0] * 1000001
    visited[0] = 1

    max_cal = 1000000

    answer = my_cal(N, M)

    print(f'#{tc} {answer}')




