# HackerRank: Circular Array Rotation

n,k,q = map(int,input().split())
A = list(map(int,input().split()))
for _ in range(q):
    print(A[(int(input())-k)%n])
