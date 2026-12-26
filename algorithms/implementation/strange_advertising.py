# HackerRank: Viral Advertising

s = 5
t = 0
for _ in range(int(input())):
    t += s//2
    s = s//2*3
print(t)
