# HackerRank: Journey to the Moon
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, m = data[0], data[1]
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for i in range(m):
        a, b = find(data[2 + 2 * i]), find(data[3 + 2 * i])
        parent[a] = b
    size = [0] * n
    for x in range(n):
        size[find(x)] += 1
    print((n * n - sum(s * s for s in size)) // 2)

main()
