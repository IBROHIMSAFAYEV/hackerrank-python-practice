# HackerRank: Crossword Puzzle

g = [list(input().strip()) for _ in range(10)]
words = input().strip().split(';')
slots = []
for d in range(2):
    for i in range(10):
        run = []
        for j in range(11):
            p = (i, j) if d == 0 else (j, i)
            if j < 10 and g[p[0]][p[1]] == '-':
                run.append(p)
            else:
                if len(run) > 1:
                    slots.append(run)
                run = []

def go(k):
    if k == len(slots):
        return True
    s = slots[k]
    for idx, w in enumerate(words):
        if w is None or len(w) != len(s):
            continue
        if any(g[a][b] not in ('-', ch) for (a, b), ch in zip(s, w)):
            continue
        old = [g[a][b] for a, b in s]
        for (a, b), ch in zip(s, w):
            g[a][b] = ch
        words[idx] = None
        if go(k + 1):
            return True
        words[idx] = w
        for (a, b), ch in zip(s, old):
            g[a][b] = ch
    return False

go(0)
for r in g:
    print(''.join(r))
