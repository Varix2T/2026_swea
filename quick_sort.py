# import sys
# sys.stdin = open("quick_sort.txt", "r")

def partition(arr, s, e):

    p = arr[s]
    l = s+1
    r = e

    while True:

        while l<=r and arr[l] <= p:
            l += 1

        while l<=r and arr[r] >= p:
            r -= 1

        if l <= r:
            arr[l], arr[r] = arr[r], arr[l]

        else:
            break

    arr[s], arr[r] = arr[r], arr[s]

    return r

def q_sort(arr, s, e):

    if s < e:

        p = partition(arr, s, e)
        q_sort(arr, s, p-1)
        q_sort(arr, p+1, e)



T = int(input())
for tc in range(1, T+1):

    N = int(input())

    arr = list(map(int, input().split()))

    # print(arr)

    q_sort(arr, 0, N-1)

    print(f'#{tc} {arr[N//2]}')