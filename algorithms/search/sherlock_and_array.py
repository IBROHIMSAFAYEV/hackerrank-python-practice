# HackerRank: Sherlock and Array

for _ in range(int(input())):
    input()
    a = list(map(int, input().split()))
    total = sum(a)
    left = 0
    ok = False
    for v in a:
        if 2 * left + v == total:
            ok = True
            break
        left += v
    print('YES' if ok else 'NO')
