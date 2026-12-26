# HackerRank: Append and Delete

s = input().strip()
t = input().strip()
k = int(input())
c = 0
while c < min(len(s),len(t)) and s[c] == t[c]:
    c += 1
need = len(s)+len(t)-2*c
ok = k >= len(s)+len(t) or (k >= need and (k-need)%2 == 0)
print('Yes' if ok else 'No')
