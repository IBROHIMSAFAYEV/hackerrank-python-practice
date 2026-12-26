# HackerRank: Jumping on the Clouds

n = int(input())
c = input().split()
i = j = 0
while i < n-1:
    i += 2 if i+2 < n and c[i+2] == '0' else 1
    j += 1
print(j)
