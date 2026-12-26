# HackerRank: Jack goes to Rapture 

import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, m = data[0], data[1]
    us, vs, ws = data[2:2 + 3 * m:3], data[3:2 + 3 * m:3], data[4:2 + 3 * m:3]
    parent = list(range(n + 1))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    # The fare of a path is its largest edge, so join edges in order
    # until the first and last stations are connected.
    if n == 1:
        print(0)
        return
    for i in sorted(range(m), key=ws.__getitem__):
        a, b = find(us[i]), find(vs[i])
        if a != b:
            parent[a] = b
            if find(1) == find(n):
                print(ws[i])
                return
    print('NO PATH EXISTS')


main()
