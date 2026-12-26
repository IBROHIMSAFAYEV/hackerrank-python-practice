# HackerRank: Fair Rations
input()
p = r = 0
for x in map(int,input().split()):
    p ^= x & 1
    r += 2*p
print('NO' if p else r)
