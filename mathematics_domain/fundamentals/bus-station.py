# HackerRank: Bus Station
# https://www.hackerrank.com/challenges/bus-station/problem

input()
S=set()
t=0
for v in map(int,input().split()):
    t+=v
    S.add(t)
r=[x for x in sorted(S) if t%x==0 and all(y in S for y in range(x,t+1,x))]
print(*r)
