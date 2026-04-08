import sys
sys.stdin = open("min_fee.txt", "r")

def getcost():
    INF = 100*N*N
    D = [[INF] * N for _ in range(N)]

    Q = [(0,0)]
    D[0][0] = 0
    head = 0

    while head < len(Q):
        curR, curC = Q[head]
        head += 1

        for dr, dc in [(0,1), (1,0), (0,-1), (-1,0)]:
            newR = curR + dr
            newC = curC + dc

            if 0<=newR<N and 0<=newC<N:
                t = max(arr[newR][newC] - arr[curR][curC], 0) + 1

                if D[newR][newC] > D[curR][curC] + t :
                    D[newR][newC] = D[curR][curC] + t
                    Q.append((newR, newC))

    return D[N-1][N-1]

T = int(input())
for tc in range(1, T+1):

    N = int(input())
    arr = [list(map(int, input().split())) for _ in range(N)]

    print(f'#{tc} {getcost()}')