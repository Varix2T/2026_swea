def change(k, numbers):
    if k==cnt:
        print(numbers)
        return

    for i in range(N-1):
        for j in range(i+1, N):
            numbers[i], numbers[j] = numbers[j], numbers[i]
            change(k+1, numbers)
            numbers[i], numbers[j] = numbers[j], numbers[i]  # 처음 값을 기준으로 다시 교환이 이루어져야 하므로 처음 값으로 만들어 주기


N = 4
cnt = 2
numbers = ['3','2','8','8']

visited = [[] for _ in range(cnt)]
change(0, numbers)
# value = int(''.join(numbers))