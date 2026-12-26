# HackerRank: Knapsack

for _ in range(int(input())):
    n, k = map(int, input().split())
    a = set(map(int, input().split()))
    d = [True] + [False] * k
    for x in a:
        for i in range(x, k + 1):
            if d[i - x]:
                d[i] = True
    print(max(i for i in range(k + 1) if d[i]))
