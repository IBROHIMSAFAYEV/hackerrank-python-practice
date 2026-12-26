# HackerRank: Library Fine

d,m,y = map(int,input().split())
D,M,Y = map(int,input().split())
if (y,m,d) <= (Y,M,D):
    print(0)
elif y > Y:
    print(10000)
elif m > M:
    print(500*(m-M))
else:
    print(15*(d-D))
