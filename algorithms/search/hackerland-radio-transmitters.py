# HackerRank: Hackerland Radio Transmitters

n, k = map(int, input().split())
x = sorted(set(map(int, input().split())))
n = len(x)
i = 0
count = 0
while i < n:
    count += 1
    reach = x[i] + k
    while i < n and x[i] <= reach:
        i += 1
    reach = x[i - 1] + k
    while i < n and x[i] <= reach:
        i += 1
print(count)
