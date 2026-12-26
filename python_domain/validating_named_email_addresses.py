# HackerRank: Validating and Parsing Email Addresses
# Enter your code here. Read input from STDIN. Print output to STDOUT
import email.utils
import re
n = int(input())
for _ in range(n):
    line = input()
    name, addr = email.utils.parseaddr(line)
    if re.match(r'^[a-zA-Z][\w.-]*@[a-zA-Z]+\.[a-zA-Z]{1,3}$', addr):
        print(line)
