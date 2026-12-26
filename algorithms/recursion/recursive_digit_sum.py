# HackerRank: Recursive Digit Sum

n, k = input().split()

def sup(s):
    if len(s) == 1:
        return s
    return sup(str(sum(map(int, s))))

print(sup(str(sum(map(int, n)) * int(k))))
