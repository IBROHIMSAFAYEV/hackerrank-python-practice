# HackerRank: Grading Students

n = int(input())
for _ in range(n):
    g = int(input())
    if g >= 38 and g % 5 >= 3:
        g += 5 - g % 5
    print(g)
