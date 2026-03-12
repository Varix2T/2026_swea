# import sys
# sys.stdin = open("hwamool.dork.txt", "r")

def fun(x):
    return x[1]


T = int(input())
for tc in range(1, T+1):

    N = int(input())
    s_e_list = [list(map(int, input().split())) for _ in range(N)]

    # print(s_e_list)
    s_e_list.sort(key=fun)
    # 또는 이렇게 풀 수 있음
    # s_e_list.sort(key = lambda x:x[1])

    # print(s_e_list)

    my_cnt = 0
    last_end_time = 0

    for i in range(len(s_e_list)):

        if s_e_list[i][0] >= last_end_time:
            if s_e_list[i][1] >= last_end_time:
                my_cnt += 1
                last_end_time = s_e_list[i][1]

    # 또는 이렇게 풀 수 있음

    # for i in range(N):
    #
    #     start_time, end_time = s_e_list[i]
    #         if last_end_time <= start_time:
    #             my_cnt += 1
    #             last_end_time = end_time

    print(f'#{tc} {my_cnt}')









