import sys
sys.stdin = open("minimum_spanning_tree.txt", "r")

from heapq import heappop, heappush

def prim(start_node):

    # INF = float('inf')
    pq = [(0, start_node)]
    visited = [False] * (V+1)
    # visited 대신 MST = [0] * (V+1)을 사용할 수도 있다
    total_w = 0
    count_node = 0

    while pq:
        weight, node = heappop(pq)

        # 이 부분 중요함 *****
        if visited[node]:
            continue

        visited[node] = True
        total_w += weight
        count_node += 1

        # 모든 정점을 다 연결했다면 조기 종료
        if count_node == V+1:
            break

        for next_weight, next_node in graph[node]:
            if not visited[next_node]:
                heappush(pq, (next_weight, next_node))

    return total_w


T = int(input())
for tc in range(1, T+1):

    V, E = map(int, input().split())
    arr = [list(map(int, input().split())) for _ in range(E)]

    # print(arr)

    graph = [[] for _ in range(V+1)]

    for i in range(E):
        s, e, w = arr[i]
        graph[s].append((w, e))
        graph[e].append((w, s))

    # print(graph)

    result = prim(0)

    print(f'#{tc} {result}')
