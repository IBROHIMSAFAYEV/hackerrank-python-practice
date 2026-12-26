# HackerRank: Collections.OrderedDict()

# Enter your code here. Read input from STDIN. Print output to STDOUT
from collections import OrderedDict
d = OrderedDict()
for _ in range(int(input())):
    *name, price = input().split()
    name = ' '.join(name)
    d[name] = d.get(name, 0) + int(price)
for name, price in d.items(): print(name, price)
