# HackerRank: Lisa's Workbook

n,k = map(int,input().split())
page = r = 0
for a in map(int,input().split()):
    for s in range(1,a+1,k):
        page += 1
        r += s <= page <= min(s+k-1,a)
print(r)
