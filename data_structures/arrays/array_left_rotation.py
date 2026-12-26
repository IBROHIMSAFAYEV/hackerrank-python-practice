# HackerRank: Left Rotation

n,d = map(int,input().split())
a = input().split()
d %= n
print(*(a[d:]+a[:d]))
