# HackerRank: Strange numbers
# https://www.hackerrank.com/challenges/strange-numbers/problem

from bisect import bisect_left, bisect_right
S = set(range(10))
st = list(range(1, 10))
while st:
    x = st.pop()
    for L in range(2, 20):
        y = x * L
        if len(str(y)) == L and y not in S:
            S.add(y)
            st.append(y)
S = sorted(S)
for _ in range(int(input())):
    l, r = map(int, input().split())
    print(bisect_right(S, r) - bisect_left(S, l))
