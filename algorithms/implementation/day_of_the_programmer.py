# HackerRank: Day of the Programmer

y = int(input())
if y == 1918:
    d = 26
elif y < 1918:
    d = 12 if y%4==0 else 13
else:
    d = 12 if (y%4==0 and y%100!=0) or y%400==0 else 13
print('%d.09.%d' % (d, y))
