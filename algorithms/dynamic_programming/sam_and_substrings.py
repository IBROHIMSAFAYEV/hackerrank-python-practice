# HackerRank: Sam and substrings

M = 10**9 + 7
f = r = 0
for i, ch in enumerate(input().strip()):
    f = (f * 10 + int(ch) * (i + 1)) % M
    r += f
print(r % M)
