# import sys
# sys.stdin = open("tree_height.txt", "r")

'''
나무 높이 2 3 6

2 > 6 : 짝수 번째 2번
3 > 6 : 짝수 번째 1번 + 홀수 번째 1번

짝수 번째 3, 홀수 번째 1: 총 6일
짝수 번째 2, 홀수 번째 3: 총 4일 

...이런 식으로 찾아서 가장 최소가 되는 값을 찾기

짝수 번으로 구할 수 있는 최대 횟수를 찾고 그걸 홀수 번째에 2n씩 더하면서 최솟값을 확인해 보기

'''

T = int(input())
for tc in range(1, T+1):

    N = int(input())
    tree = list(map(int, input().split()))

    # print(N)
    # print(tree)

    max_tree_h = max(tree)  # 목표치인 가장 높은 나무의 높이를 구함

    new_tree =[]  # 앞으로 채워나가야할 높이만을 담은 새로운 리스트 생성

    for t in tree:
        new_tree.append(max_tree_h-t)

    cnt_even = 0
    cnt_odd = 0

    for nt in new_tree:

        if nt >= 2:

            while nt > 1:

                nt -= 2
                cnt_even += 1

            cnt_odd += 1

        if nt == 1:

            cnt_odd += 1

        if nt == 0:

            continue

    print(cnt_even, cnt_odd)

    # cnt_even의 값을 하나씩 줄일 때마다 cnt_odd의 값이 2씩 증가. 이때 가장 적은 값이 나오는 총합을 구하면 됨
    # 또한 값이 감소한 뒤 다시 증가하는 시점부터는 계속 증가하므로 그때부터는 break를 해도 됨

    # 짝수의 경우 값에 곱하기 2, 홀수의 경우에는 곱하기 2 + 1














