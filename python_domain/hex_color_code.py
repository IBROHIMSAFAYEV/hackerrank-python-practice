# HackerRank: Hex Color Code

# Enter your code here. Read input from STDIN. Print output to STDOUT
import re
n = int(input())
in_braces = False
for _ in range(n):
    line = input()
    if '{' in line: in_braces = True
    if '}' in line: in_braces = False
    if in_braces:
        for m in re.findall(r'(?<!^)(#[0-9a-fA-F]{3,6})', line):
            print(m)
