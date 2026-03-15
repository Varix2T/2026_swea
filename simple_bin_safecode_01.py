# import sys
# sys.stdin = open("simple_bin_safecode.txt", "r")

T = int(input())
for tc in range(1, T+1):

    N, M = map(int, input().split())

    arr = [list(input()) for _ in range(N)]

    # print(arr)

    # arr을 뒤에서부터 보다가 1을 발견하면 그 자리 기준 앞 56개까지 수를 보기

    sc_list = []


    for idx in range(N):
        for i in range(M-1, -1, -1):
            if arr[idx][i] == '1':
                # for문 쓰지 말고 슬라이싱 쓰기
                sc_list = arr[idx][i-55:i+1]
                break

    # print(sc_list)

    seperate_sc = []

    for i in range(0, 56, 7):
        seperate_sc.append(sc_list[i:i+7])

    # print(seperate_sc)

    code_dict = {'0001101': '0','0011001' : '1', '0010011' :'2','0111101': '3','0100011': '4','0110001': '5' ,'0101111': '6','0111011': '7','0110111': '8','0001011': '9'}

    safe_code = []

    for i in range(8):
        safe_num = ''.join(seperate_sc[i])
        safe_code.append(code_dict[safe_num])

    # print(safe_code)

    odd_sc = 0
    even_sc = 0

    for o in range(0, 8, 2):
        odd_sc += int(safe_code[o])

    for e in range(1, 9, 2):
        even_sc += int(safe_code[e])

    if ((3*odd_sc) + even_sc) % 10 == 0:

        result = odd_sc + even_sc

    else:
        result = 0

    print(f'#{tc} {result}')
