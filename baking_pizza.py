import sys
sys.stdin = open("baking_pizza.txt", "r")


T = int(input())
for tc in range(1):

    N, M = map(int, input().split())
    arr = list(map(int, input().split()))

    # print(arr)

    # q = []
    # for cheese in range(N):
    #     q.append(arr[cheese])
    # print(q)
    # print(arr)
    #
    # idx_cnt = N
    # while len(q) > 1:
    #     for c_idx in range(len(q)): # 화덕에 돌아가는 동안 인덱스가 변하므로
    #         q[c_idx] = q[c_idx//2]
    #         if q[c_idx] == 0:
    #             if q[0] == q[c_idx]:
    #                 q.pop(0)
    #                 q[0] = arr[idx_cnt]
    #                 idx_cnt += 1
    #             else:
    #                 continue
    #         else:
    #             if c_idx == 0:
    #                 c_idx = N-1
    #             else:
    #                 c_idx -= 1
    # print()

    # q = []
    # for i in range(1, M+1):
    #     q.append(i)
    #
    # print(q)
    #
    # oven = [] * N
    # for p in range(N):
    #     oven.append(arr[p])
    #
    # print(oven)
    # # while len(q) == 1:


    # q 안에 있는 요소들이 N%i + N*n번씩 돌 때마다 0이 되면 그 값을 pop 하고 arr[3]. arr[4] 값을 넣고(남아 있는 값 중 최대 N개를 넣고) 돌림

    oven = [] * N

    for _ in range(N):
        oven.append(arr[0])
        arr.pop(0)

    print(oven)
    # print(arr)
    new_oven = [0] * N

    # oven에 있는 초기 치즈 값을 받아서 값을 2로 나누고 인덱스 번호가 0이면 0,3,6번 돌릴 때 0이 되면 값을 빼는 코드를 작성

    for k in range(N):
        new_oven[(N-1+k) % N] = oven[k]//2

        if k == 0 and oven[k] == 0 and arr:
            oven.pop(0)
            oven[0] = arr[0]
            arr.pop(0)

    print(oven)
    print(new_oven)
















