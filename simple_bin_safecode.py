# import sys
# sys.stdin = open("simple_bin_safecode.txt", "r")

def check(odd, even):

    sum_o = 0
    sum_e = 0

    for o in odd:
        sum_o += o

    for e in even:
        sum_e += e

    if ((3 * sum_o) + sum_e) % 10 == 0:
        return sum_o + sum_e

    else:
        return 0


T = int(input())
for tc in range(1, T+1):

    N, M = map(int, input().split())

    # 문제에서 암호코드는 8개의 숫자로 이루어져 있고
    # 숫자 하나 당 7개의 비트로 암호화되어 주어진다고 하였기 때문에
    # 즉 한 줄당 56개의 숫자를 보면 됨.
    # 그리고 암호코드 그림 보면 처음 시작은 0 (사실 이건 의미 없음)
    # 가장 끝자리는 1로 끝남 << 이게 중요함

    arr = [list(map(int, input())) for _ in range(N)]
    # print(arr)

    find_idx = []


    # arr의 한 줄씩을 볼 거임
    for idx in range(N):
        # 만약 한 줄씩 보다가 1이 있어?
        if 1 in arr[idx]:
            # 그 idx 번호 find_idx에다가 모아놔
            find_idx.append(idx)

    # print(find_idx)  # [1, 2, 3, 4, 5, 6, 7] 잘했으

    # 해당 arr[idx]의 부분을 떼어서 거꾸로 보다가 1을 발견 > 거기서부터 56개를 추출함
    # 몇 번 반복? len(find_idx)만큼

    safe_code = []
    fin_safe_code = []

    # 1이 포함된 줄들을 한 줄씩 돌 건데,
    for i in find_idx:
        # 한 줄 안에 있는 요소들을 뒤에서부터 보면서 갈 때 1을 발견하게 되면
        for k in range(M-1, -1, -1):
            if arr[i][k] == 1:
                for c in range(k-55, k+1):
                    safe_code.append(arr[i][c])
                break
                # break 없으면 한 줄 안에 있는 모든 1을 기준으로 계산이 이루어지므로

    # print(safe_code)
    # print(len(safe_code))

    # 1. 먼저 56개씩 잘라서 '행'별로 모으기
    rows = []
    for i in range(0, len(safe_code), 56):
        # 슬라이싱 활용하기
        rows.append(safe_code[i: i + 56])

    # print(rows)

    # 2. 각 행(56비트)을 다시 7비트씩 잘라 암호 숫자로 만들기

    for row in rows:
        segmented_row = []
        for j in range(0, 56, 7):
            segmented_row.append(row[j: j + 7])
        fin_safe_code.append(segmented_row)

    # print(fin_safe_code)

    # 0부터 9까지의 암호 비트 패턴 (문제 참조)
    code_dict = {
        "0001101": 0, "0011001": 1, "0010011": 2, "0111101": 3, "0100011": 4,
        "0110001": 5, "0101111": 6, "0111011": 7, "0110111": 8, "0001011": 9
    }

    # 변환된 숫자를 담을 리스트
    decoded_nums = []

    # 첫 번째 행(fin_safe_code[0])에 있는 8개의 암호 덩어리를 숫자로 변환
    for bit_list in fin_safe_code[0]:
        # 1. 7개의 숫자 리스트를 하나의 문자열로 합치기
        bit_str = "".join(map(str, bit_list))

        # 2. 딕셔너리에서 숫자 찾아서 넣기
        decoded_nums.append(code_dict[bit_str])

    # print(decoded_nums)  # [1, 2, 3, 4, 5, 6, 7, 8] 처럼 8개 숫자가 나옴

    # 홀수 자리
    odd_num = []
    for od in range(0, len(decoded_nums), 2):
        odd_num.append(decoded_nums[od])

    # 짝수 자리
    even_num = []
    for ev in range(1, len(decoded_nums)+1, 2):
        even_num.append(decoded_nums[ev])

    # print(odd_num)
    # print(even_num)

    # 함수 작동
    result = check(odd_num, even_num)
    print(f'#{tc} {result}')




