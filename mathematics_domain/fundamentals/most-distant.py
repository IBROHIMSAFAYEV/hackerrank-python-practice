# HackerRank: Most Distant
# https://www.hackerrank.com/challenges/most-distant/problem

from math import hypot
xs=[]
ys=[]
for _ in range(int(input())):
    x,y=map(int,input().split())
    if y==0:
        xs.append(x)
    if x==0:
        ys.append(y)
r=0
if xs:
    r=max(r,max(xs)-min(xs))
if ys:
    r=max(r,max(ys)-min(ys))
if xs and ys:
    r=max(r,hypot(max(map(abs,xs)),max(map(abs,ys))))
print("%.9f"%r)
