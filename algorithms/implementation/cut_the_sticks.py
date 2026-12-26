# HackerRank: Cut the sticks

input()
A = list(map(int,input().split()))
while A:
    print(len(A))
    m = min(A)
    A = [x-m for x in A if x > m]
