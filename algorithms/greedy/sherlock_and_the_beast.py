# HackerRank: Sherlock and The Beast

for _ in range(int(input())):
        n = int(input())
        t = [x for x in (0, 5, 10) if x <= n and (n - x) % 3 == 0]
        print('5' * (n - t[0]) + '3' * t[0] if t else -1)
        
