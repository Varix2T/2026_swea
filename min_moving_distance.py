import sys
sys.stdin = open("min_moving_distance.txt", "r")

from heapq import heappop, heappush

def dijkstra(start_node):
    pq = [(0, start_node)]
    dists =

T = int(input())
for tc in range(1, T+1):

    N, E = map(int, input().split())

    start_node = 0
    graph = [[] for _ in range(N)]

    for i in range(E):
        s, e, w = map(int, input().split())
        graph[s].append((w, e))

    result = dijkstra(0)
    print(result)