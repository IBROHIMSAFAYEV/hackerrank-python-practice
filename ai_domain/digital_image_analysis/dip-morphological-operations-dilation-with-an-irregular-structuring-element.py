# HackerRank: Dilation with an irregular structuring element
# https://www.hackerrank.com/challenges/dip-morphological-operations-dilation-with-an-irregular-structuring-element/problem

img = ["0000", "0110", "0000"]
out = [["0"] * 4 for _ in range(3)]
# offsets of the element relative to its bottom-left origin
for r in range(3):
    for c in range(4):
        if img[r][c] == "1":
            for i, j in ((-1, 0), (0, 0), (0, 1)):
                if 0 <= r + i < 3 and 0 <= c + j < 4:
                    out[r + i][c + j] = "1"
for row in out:
    print("".join(row))
