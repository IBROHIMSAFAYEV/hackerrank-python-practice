# HackerRank: Validating Credit Card Numbers

# Enter your code here. Read input from STDIN. Print output to STDOUT
import re
for _ in range(int(input())):
    s = input()
    ok = bool(re.match(r'^[456]\d{3}(-?\d{4}){3}$', s)) and not re.search(r'(\d)\1\1\1', s.replace('-', ''))
    print('Valid' if ok else 'Invalid')
