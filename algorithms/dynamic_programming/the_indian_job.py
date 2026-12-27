# HackerRank: The Indian Job

for _ in range(int(input())):
    n, g = map(int, input().split())
    a = list(map(int, input().split()))
    s = sum(a)
    b = 1  # bit t is set when some robbers need exactly t minutes in total
    for x in a:
        b |= b << x
    ok = any(b >> t & 1 for t in range(max(0, s - g), min(s, g) + 1))
    print('YES' if ok else 'NO')
