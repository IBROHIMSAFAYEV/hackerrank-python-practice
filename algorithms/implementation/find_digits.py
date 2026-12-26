# HackerRank: Find Digits
for _ in range(int(input())):
    s = input().strip()
    n = int(s)
    print(sum(c!='0' and n%int(c)==0 for c in s))
