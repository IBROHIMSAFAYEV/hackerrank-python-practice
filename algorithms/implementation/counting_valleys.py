# HackerRank: Counting Valleys

input()
h = v = 0
for c in input().strip():
    h += 1 if c == 'U' else -1
    if h == 0 and c == 'U':
        v += 1
print(v)
