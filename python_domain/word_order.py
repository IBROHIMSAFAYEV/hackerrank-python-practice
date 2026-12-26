# HackerRank: Word Order

# Enter your code here. Read input from STDIN. Print output to STDOUT
from collections import Counter
n = int(input())
words = [input() for _ in range(n)]
c = Counter(words)
print(len(c))
print(*c.values())
