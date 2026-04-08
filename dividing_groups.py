# import sys
# sys.stdin = open("dividing_groups.txt", "r")


def dfs(node):
    visited[node] = 1

    for next_node in graph[node]:
        if not visited[next_node]:
            dfs(next_node)


T = int(input())
for tc in range(1, T+1):

    N, M = map(int, input().split())
    arr = list(map(int, input().split()))
    # print(arr)

    n_arr = []
    for i in range(0,len(arr),2):
        n_arr.append([arr[i],arr[i+1]])
    # print(n_arr)

    graph = [[] for _ in range(N+1)]
    visited = [0] * (N+1)
    visited[0] = 1

    for i in range(M):
        st, end = n_arr[i]
        graph[st].append(end)
        graph[end].append(st)

    # print(graph)

    count_group = 0

    for k in range(1, N + 1):
        if not visited[k]:
            count_group += 1
            dfs(k)

    print(f'#{tc} {count_group}')

