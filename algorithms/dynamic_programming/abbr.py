# HackerRank: Abbreviation

for _ in range(int(input())):
    a = input().strip()
    b = input().strip()
    m = {}
    for i, ch in enumerate(b):
        m[ch] = m.get(ch, 0) | (1 << i)
    s = 1
    for ch in a:
        up = (s & m.get(ch.upper(), 0)) << 1
        if ch.islower():
            s |= up
        else:
            s = up
    print('YES' if (s >> len(b)) & 1 else 'NO')
