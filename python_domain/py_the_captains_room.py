# HackerRank: The Captain's Room

# Enter your code here. Read input from STDIN. Print output to STDOUT
from collections import Counter
k = int(input())
nums = list(map(int, input().split()))
c = Counter(nums)
print([num for num, cnt in c.items() if cnt == 1][0])
