# HackerRank: Maximizing Mission Points

import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, dlat, dlon = data[:3]
    X = data[3::4]
    Y = data[4::4]
    H = data[5::4]
    P = data[6::4]
    size = 1
    while size < n:
        size *= 2
    total = 2 * size
    x0 = [10 ** 9] * total
    x1 = [-10 ** 9] * total
    y0 = [10 ** 9] * total
    y1 = [-10 ** 9] * total
    best = [0] * total
    leaf = [0] * n
    stack = [(1, list(range(n)), size)]
    while stack:
        v, ids, cap = stack.pop()
        if not ids:
            continue
        xs = [X[i] for i in ids]
        ys = [Y[i] for i in ids]
        x0[v], x1[v], y0[v], y1[v] = min(xs), max(xs), min(ys), max(ys)
        if cap == 1:
            leaf[ids[0]] = v
            continue
        if x1[v] - x0[v] > y1[v] - y0[v]:
            ids.sort(key=X.__getitem__)
        else:
            ids.sort(key=Y.__getitem__)
        half = (len(ids) + 1) // 2
        stack.append((2 * v, ids[:half], cap // 2))
        stack.append((2 * v + 1, ids[half:], cap // 2))
    answer = 0
    for i in sorted(range(n), key=H.__getitem__):
        a, b, c, d = X[i] - dlat, X[i] + dlat, Y[i] - dlon, Y[i] + dlon
        top = 0
        stack = [1]
        while stack:
            v = stack.pop()
            if best[v] <= top or x1[v] < a or x0[v] > b or y1[v] < c or y0[v] > d:
                continue
            if a <= x0[v] and x1[v] <= b and c <= y0[v] and y1[v] <= d:
                top = best[v]
                continue
            l = 2 * v
            if best[l] > best[l + 1]:
                stack.append(l + 1)
                stack.append(l)
            else:
                stack.append(l)
                stack.append(l + 1)
        top += P[i]
        if top > answer:
            answer = top
        v = leaf[i]
        while v and best[v] < top:
            best[v] = top
            v >>= 1
    print(answer)

main()
