# HackerRank: Sherlock and Squares

for _ in range(int(input())):
    a,b = map(int,input().split())
    f = lambda x: int(x**0.5+1e-9)
    print(f(b)-f(a-1))
