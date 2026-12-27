# HackerRank: Piling Up!

from collections import deque
for _ in range(int(input())):
    n = int(input())
    cubes = deque(map(int, input().split()))
    last = float('inf')
    ok = True
    while cubes:
        cur = cubes.popleft() if cubes[0] >= cubes[-1] else cubes.pop()
        if cur > last:
            ok = False; break
        last = cur
    print('Yes' if ok else 'No')
