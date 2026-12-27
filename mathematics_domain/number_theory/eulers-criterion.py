# HackerRank: Euler's Criterion
# https://www.hackerrank.com/challenges/eulers-criterion/problem

for _ in range(int(input())):
    a, m = map(int, input().split())
    print("YES" if m == 2 or a % m == 0 or pow(a, (m - 1) // 2, m) == 1 else "NO")
