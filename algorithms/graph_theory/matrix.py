# HackerRank: Matrix

import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, k = data[0], data[1]
    end = 2 + 3 * (n - 1)
    roads = sorted(zip(data[4:end:3], data[2:end:3], data[3:end:3]),
                   reverse=True)
    machine = [False] * n
    for x in data[end:end + k]:
        machine[x] = True
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    # Keep the costliest roads unless they would join two machines.
    total = 0
    for t, a, b in roads:
        a, b = find(a), find(b)
        if machine[a] and machine[b]:
            total += t
        else:
            parent[a] = b
            machine[b] = machine[a] or machine[b]
    print(total)


main()
