# import sys
# sys.stdin = open("binary_2.txt", "r")

'''
0.101
0.5 * 1 + 0.25 * 0 + 0.125 * 1
= 0.625

value가 0보다 크고 길이가 12자리 이내인 동안
value = 0.625
value > 0.5 -> 1
value = 0.625 - 0.5
value < 0.25 -> 0 
value > 0.125 -> 1
'''

def float_to_bin(n):

    bin_f = ''
    exp = 0  # 지수 초기 설정. 반복이 돌아가면서 지수의 값이 1씩 감소함

    if n == 0:
        return 0

    while n > 0:

        exp -= 1

        if n >= 2**exp:

            remain = 1

            n = n - 2**exp

            bin_f = bin_f + str(remain)

        else:
            remain = 0

            bin_f = bin_f + str(remain)

        if len(bin_f) > 12:

            return 'overflow'

    return bin_f



T = int(input())
for tc in range(1, T+1):

    N = float(input())

    # print(N)

    result = float_to_bin(N)

    print(f'#{tc} {result}')



