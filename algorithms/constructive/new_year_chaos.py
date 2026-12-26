# HackerRank: New Year Chaos

def solve(q):
    ans = 0
    for i, p in enumerate(q):
        if p - (i + 1) > 2:
            return 'Too chaotic'
        for j in range(max(0, p - 2), i):
            if q[j] > p:
                ans += 1
    return ans

for _ in range(int(input())):
    input()
    print(solve(list(map(int, input().split()))))
