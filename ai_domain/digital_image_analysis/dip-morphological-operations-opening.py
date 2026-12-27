# HackerRank: Opening
# https://www.hackerrank.com/challenges/dip-morphological-operations-opening/problem

img = """0000000000
0111111100
0000111100
0000111100
0001111100
0000111100
0001100000
0000000000
0000000000""".split()
R, C = len(img), len(img[0])
A = {(r, c) for r in range(R) for c in range(C) if img[r][c] == "1"}
B = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
def dilate(S):
    return {(r + i, c + j) for r, c in S for i, j in B if 0 <= r + i < R and 0 <= c + j < C}
def erode(S):
    return {(r, c) for r in range(R) for c in range(C) if all((r + i, c + j) in S for i, j in B)}
print(len(dilate(erode(A))))
