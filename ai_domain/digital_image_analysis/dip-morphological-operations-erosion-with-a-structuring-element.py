# HackerRank: Erosion with a structuring element
# https://www.hackerrank.com/challenges/dip-morphological-operations-erosion-with-a-structuring-element/problem

img = ["00110", "00110", "00110", "11111"]
for r in range(4):
    print("".join("1" if all(0 <= r + d < 4 and img[r + d][c] == "1" for d in (-1, 0, 1)) else "0" for c in range(5)))
