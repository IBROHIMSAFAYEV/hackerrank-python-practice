# HackerRank: Regex Substitution
import re
n = int(input())
for _ in range(n):
    line = input()
    line = re.sub(r'(?<= )(&&|\|\|)(?= )', lambda m: 'and' if m.group() == '&&' else 'or', line)
    print(line)
