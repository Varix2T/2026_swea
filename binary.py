# import sys
# sys.stdin = open("binary.txt", "r")

def dec_to_bin(n):

    bin_num = ''

    while len(bin_num) < 4:  # 앞 자리에 0을 채우라는 건 반복이 돌아가는 횟수가 4번으로 정해진 것

        remain = n % 2

        bin_num = str(remain) + bin_num

        n = n//2

    return bin_num

T = int(input())
for tc in range(1, T+1):

    N, st = map(str, input().split())

    # print(N)
    # print(st)

    hex_value = '0123456789ABCDEF'

    result = ''
    for s in st:
        idx = int(hex_value.index(s))
        result += dec_to_bin(idx)

    print(f'#{tc} {result}')












