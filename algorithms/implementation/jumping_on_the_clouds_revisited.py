# HackerRank: Jumping on the Clouds: Revisited
n,k = map(int,input().split())
c = list(map(int,input().split()))
e = 100
i = 0
while True:
    i = (i+k)%n
    e -= 1+2*c[i]
    if i == 0:
        break
print(e)
