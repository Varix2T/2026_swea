# import sys
# sys.stdin = open("electric_bus_2.txt", "r")

def f(idx, cnt):

    global min_cnt

    if idx >= N-1:
        if min_cnt > cnt:
            min_cnt = cnt
            return

    if min_cnt <= cnt:  # 그 동안의 최소 횟수보다 더 크다면 볼 필요 없음: 백트래킹
        return

    for i in range(bus_battery[idx]+1):  # 모든 경우를 확인하기
        f(idx+i, cnt+1)


T = int(input())
for tc in range(1, T+1):

    arr = list(map(int, input().split()))
    N = arr[0]
    bus_battery = arr[1:] + [0]

    # print(N)
    # print(bus_battery)

    # 재귀 호출을 사용하기...?

    min_cnt = N

    f(0, -1)
    print(f'#{tc} {min_cnt}')