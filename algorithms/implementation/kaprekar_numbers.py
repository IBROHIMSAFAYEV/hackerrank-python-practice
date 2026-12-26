# HackerRank: Modified Kaprekar Numbers

p = int(input())
q = int(input())
R = [n for n in range(p,q+1) if sum(divmod(n*n, 10**len(str(n)))) == n]
print(*R) if R else print('INVALID RANGE')
