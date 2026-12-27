# HackerRank: Leonardo's Prime Factors
# https://www.hackerrank.com/challenges/leonardo-and-prime/problem

P=[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61]
for _ in range(int(input())):
    n=int(input())
    c=0
    r=1
    for p in P:
        r*=p
        if r>n:
            break
        c+=1
    print(c)
