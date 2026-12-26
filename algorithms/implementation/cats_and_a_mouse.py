# HackerRank: Cats and a Mouse

for _ in range(int(input())):
    x,y,z = map(int,input().split())
    a,b = abs(x-z),abs(y-z)
    print('Cat A' if a<b else 'Cat B' if b<a else 'Mouse C')
