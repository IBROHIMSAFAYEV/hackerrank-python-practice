# HackerRank: Is Fibo
# https://www.hackerrank.com/challenges/is-fibo/problem

S=set()
a,b=0,1
while a<10**20:
    S.add(a)
    a,b=b,a+b
for _ in range(int(input())):
    print("IsFibo" if int(input()) in S else "IsNotFibo")
