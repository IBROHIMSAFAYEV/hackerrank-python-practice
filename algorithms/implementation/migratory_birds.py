# HackerRank: Migratory Birds

input()
A = list(map(int,input().split()))
print(max(range(1,6), key=lambda t: (A.count(t), -t)))
