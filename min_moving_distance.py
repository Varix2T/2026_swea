import sys
sys.stdin = open("min_moving_distance.txt", "r")

from heapq import heappop, heappush

def dijkstra(start_node):
    pq = [(0, start_node)]
    dists = [INF] * (N+1)
    dists[start_node] = 0

    while pq:
        dist, node = heappop(pq)

        # 기존의 누적 거리가 새로운 누적 거리보다 값이 작을 때 --> 그대로
        # [수정 포인트]
        # 현재 꺼낸 거리(dist)가 이미 기록된 최단 거리(dists[node])보다 크다면
        # 이미 더 짧은 경로로 처리된 적이 있다는 뜻이므로 무시합니다.
        # 예를 들어 a->c로 갈 때 a->b: 1, b->c: 2, a->c: 5인 경우 1+2=3으로 이미 최소 거리가 정해졌으므로 누적을 하고 비교를 하는 과정을 건너뛰어도 됨
        if dists[node] < dist:
            continue

        # 그럼 누적을 해서 적은지 비교해 보자!
        # 현재 노드와 연결된 인접 노드들을 탐색
        for next_dist, next_node in graph[node]:
            # 새로운 후보 거리 = 현재 노드까지의 최단 거리 + 다음 지점까지의 간선 가중치(거리)
            new_dist = dist + next_dist

            # 새로운 누적거리가 해당 노드에 대한 기존 누적 거리보다 적다면
            if new_dist < dists[next_node]:
                # 해당 노드의 최단 거리 값을 업데이트
                dists[next_node] = new_dist
                # pq에 새로운 누적거리와 노드를 heappush
                heappush(pq, (new_dist, next_node))

    return dists

T = int(input())
for tc in range(1, T+1):

    N, E = map(int, input().split())

    start_node = 0
    graph = [[] for _ in range(N+1)]
    INF = int(21e8)

    # graph는 다음 경로를 가기 위한 이정표 (시작점, 도착점, 거리)
    for i in range(E):
        s, e, w = map(int, input().split())
        graph[s].append((w, e))

    result = dijkstra(0)
    print(f'#{tc} {result[N]}')