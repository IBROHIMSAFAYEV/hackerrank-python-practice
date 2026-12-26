# HackerRank: Save the Prisoner!

for _ in range(int(input())):
    n,m,s = map(int,input().split())
    print((s+m-2)%n+1)
