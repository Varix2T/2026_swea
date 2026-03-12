# import sys
# sys.stdin = open("baby_gin_game.txt", "r")

T = int(input())
for tc in range(1, T+1):

    arr = list(map(int, input().split()))

    # print(arr)

    player_1 = []
    player_2 = []

    for i in range(0,len(arr),2):
        player_1.append(arr[i])

    for k in range(1,len(arr)+1,2):
        player_2.append(arr[k])

    # print(player_1)  # [9, 5, 5, 1, 4, 2]
    # print(player_2)  # [9, 6, 6, 1, 2, 1]

    N = 3

    # 카운팅 정렬 활용하기
    c1 = [0] * 12  # 총 0~9장을 검사하기 때문에. 10을 해도 되지만 여유있게 12로
    c2 = [0] * 12
    one_idx = 0
    two_idx = 0
    answer = 0


    for a in range(6):

        c1[player_1[a]] += 1

        for c in range(10):

            if c1[c] >= 1 and c1[c+1] >= 1 and c1[c+2] >= 1:
                answer = 1
                break

            if c1[c] >= 3:
                answer = 1
                break

        if answer != 0:  # 누군가의 승리가 결정되었을 때
            break

        c2[player_2[a]] += 1

        for c in range(10):

            if c2[c] >= 1 and c2[c + 1] >= 1 and c2[c + 2] >= 1:
                answer = 2
                break

            if c2[c] >= 3:
                answer = 2
                break

        if answer != 0:
            break

    print(f'#{tc} {answer}')






