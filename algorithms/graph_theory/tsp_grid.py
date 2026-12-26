# HackerRank: Travelling Salesman in a Grid

import sys


def main():
    data = list(map(int, sys.stdin.read().split()))
    m, n = data[0], data[1]
    p = 2
    right = []
    for _ in range(m):
        right.append(data[p:p + n - 1])
        p += n - 1
    down = []
    for _ in range(m - 1):
        down.append(data[p:p + n])
        p += n
    if m * n % 2 or m == 1 or n == 1:
        print(0)
        return

    # Broken-profile DP over plugs: 0 none, 1 = "(", 2 = ")".
    # Position j holds the left plug of cell j, position j+1 the upper one.
    def partner(s, i):
        step = 1 if s[i] == 1 else -1
        depth = 0
        while True:
            if s[i] == 1:
                depth += 1
            elif s[i] == 2:
                depth -= 1
            if depth == 0:
                return i
            i += step

    states = {(0,) * (n + 1): 0}
    answer = 0
    for r in range(m):
        for c in range(n):
            new = {}
            cr = right[r][c] if c + 1 < n else None
            cd = down[r][c] if r + 1 < m else None

            def put(s, a, b, cost):
                t = s[:c] + (a, b) + s[c + 2:]
                if new.get(t, cost + 1) > cost:
                    new[t] = cost

            for s, cost in states.items():
                a, b = s[c], s[c + 1]
                if a == 0 and b == 0:
                    if cr is not None and cd is not None:
                        put(s, 1, 2, cost + cr + cd)
                elif a == 0 or b == 0:
                    x = a or b
                    if cd is not None:
                        put(s, x, 0, cost + cd)
                    if cr is not None:
                        put(s, 0, x, cost + cr)
                elif a == 1 and b == 2:
                    if r == m - 1 and c == n - 1:
                        answer = cost
                elif a == 2 and b == 1:
                    put(s, 0, 0, cost)
                else:
                    if a == 1:
                        q = partner(s, c + 1)
                        t = s[:q] + (1,) + s[q + 1:]
                    else:
                        q = partner(s, c)
                        t = s[:q] + (2,) + s[q + 1:]
                    put(t, 0, 0, cost)
            states = new
        states = {(0,) + s[:-1]: v for s, v in states.items() if s[-1] == 0}
    print(answer)


main()
