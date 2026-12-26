# HackerRank: Bill Division

n,k = map(int,input().split())
A = list(map(int,input().split()))
b = int(input())
d = b-(sum(A)-A[k])//2
print(d if d else 'Bon Appetit')
