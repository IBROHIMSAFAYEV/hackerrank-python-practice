# HackerRank: Missing Numbers

from collections import Counter
input()
a = Counter(map(int, input().split()))
input()
b = Counter(map(int, input().split()))
print(*sorted(v for v in b if b[v] != a[v]))
