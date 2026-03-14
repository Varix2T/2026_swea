import sys
sys.stdin = open("jumper_distribution.txt", "r")

T = int(input())
for tc in range(1, T+1):

    N = int(input())
    A_list = list(map(int, input().split()))
    H_list = list(map(int, input().split()))

