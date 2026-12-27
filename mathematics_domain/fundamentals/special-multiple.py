# HackerRank: Special Multiple
# https://www.hackerrank.com/challenges/special-multiple/problem

from collections import deque
def solve(n):
    q=deque([(9%n,"9")])
    seen={9%n}
    while q:
        r,s=q.popleft()
        if r==0:
            return s
        for d in (0,9):
            t=(r*10+d)%n
            if t not in seen:
                seen.add(t)
                q.append((t,s+str(d)))
memo={}
for _ in range(int(input())):
    n=int(input())
    if n not in memo:
        memo[n]=solve(n)
    print(memo[n])
