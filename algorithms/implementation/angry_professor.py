# HackerRank: Angry Professor

for _ in range(int(input())):
    n,k = map(int,input().split())
    c = sum(int(x)<=0 for x in input().split())
    print('YES' if c<k else 'NO')
