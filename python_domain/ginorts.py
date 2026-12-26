# HackerRank: ginortS
# Enter your code here. Read input from STDIN. Print output to STDOUT
s = input()
print(*sorted(s, key=lambda c: (c.isdigit(), c.isdigit() and int(c) % 2 == 0, c.isupper(), c)), sep='')
