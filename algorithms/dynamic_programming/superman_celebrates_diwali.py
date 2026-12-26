# HackerRank: Superman Celebrates Diwali

import sys

def main():
    inp = sys.stdin.buffer
    n, h, loss = map(int, inp.readline().split())
    people = [[0] * n for _ in range(h + 1)]
    for i in range(n):
        for f in inp.readline().split()[1:]:
            people[int(f)][i] += 1
    best = [0] * (h + 1)  # best total when standing on floor f of any building
    cur = [0] * n
    for f in range(h, 0, -1):
        b = best[f + loss] if f + loss <= h else 0
        cur = [(x if x > b else b) + c for x, c in zip(cur, people[f])]
        best[f] = max(cur)
    print(best[1])

main()
