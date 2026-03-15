# import sys
# sys.stdin = open("jeongsik_bankwork.txt", "r")

T = int(input())
for tc in range(1, T+1):

    my_bin = list(input())
    my_tri = list(input())

    # print(my_bin, my_tri)  # ['1', '0', '1', '0'] ['2', '1', '2']

    # 10진수로 바꾸어 보기?

    s_b = int(''.join(my_bin),2)
    s_c = int(''.join(my_tri),3)

    # print(s_b, s_c)  # 10, 23

    # 2진수 후보 목록
    bin_cand = []

    for i in range(len(my_bin)):
        original = my_bin[i]  # 원래 값을 보관하기

        # 숫자 반전 (0을 1로, 1을 0으로)
        if original == '0':
            my_bin[i] = '1'

        else:
            my_bin[i] = '0'

        # 10진수로 변환해서 저장하기
        bin_cand.append(int(''.join(my_bin),2))

        # 다음 자리를 위해 원상 복구 (매우 중요)
        my_bin[i] = original

    result = 0  # 수정된 2진수와 3진수가 일치할 때의 결과값

    for i in range(len(my_tri)):
        original = my_tri[i]

        for d in ['0', '1', '2']:
            if d != original:
                my_tri[i] = d

                # 10진수 변환
                tri_to_digit = int(''.join(my_tri), 3)

                # 이진수 후보 중에 있다면 그게 정답
                if tri_to_digit in bin_cand:
                    result = tri_to_digit
                    break

                # 다음 자리를 위해 원상 복구 (매우 중요)
                my_tri[i] = original

        if result:
            break

    print(f'#{tc} {result}')



