# HackerRank: Ice Cream Parlor

def solve(m, arr):
    seen = {}
    for i, c in enumerate(arr, 1):
        if m - c in seen:
            return seen[m - c], i
        seen[c] = i
    return ()

for _ in range(int(input())):
    m = int(input())
    n = int(input())
    print(*solve(m, list(map(int, input().split()))))
