import sys
sys.stdin = open("janghoons_high_shelf.txt", "r")

T = int(input())
for tc in range(1, T+1):

    N, B = map(int, input().split())
    S_list = list(map(int, input().split()))

    print(S_list)