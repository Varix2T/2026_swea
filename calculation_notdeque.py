import sys
sys.stdin = open("calculation.txt", "r")

from collections import deque

def my_cal(n, m):
    q = [n]  # 일반 리스트 사용
    head = 0 # 현재 처리할 데이터의 위치(포인터)

    while head < len(q):
        cur = q[head] # popleft() 대신 인덱스로 접근
        head += 1

        if cur == m:
            return visited[cur]

        for new in (cur+1, cur-1, cur*2, cur-10):
            if 1 <= new <= max_cal and visited[new] == 0:
                visited[new] = visited[cur] + 1
                q.append(new)


T = int(input())
for tc in range(1, T+1):

    N, M = map(int, input().split())

    visited = [0] * 1000001
    visited[0] = 1

    max_cal = 1000000

    answer = my_cal(N, M)

    print(f'#{tc} {answer}')




