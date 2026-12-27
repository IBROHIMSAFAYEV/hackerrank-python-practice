# HackerRank: Points On a Line
# https://www.hackerrank.com/challenges/points-on-a-line/problem

p = [tuple(map(int, input().split())) for _ in range(int(input()))]
print("YES" if len(set(x for x, y in p)) == 1 or len(set(y for x, y in p)) == 1 else "NO")
