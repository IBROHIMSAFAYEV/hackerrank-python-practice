# HackerRank: Hexagonal Grid

for _ in range(int(input())):
    n = int(input())
    a = input().strip()
    b = input().strip()
    # in the order a0 b0 a1 b1 ... every hexagon touches the next two
    free = [i for i, c in enumerate(''.join(x + y for x, y in zip(a, b))) if c == '0']
    ok = len(free) % 2 == 0 and all(free[i + 1] - free[i] <= 2 for i in range(0, len(free), 2))
    print('YES' if ok else 'NO')
