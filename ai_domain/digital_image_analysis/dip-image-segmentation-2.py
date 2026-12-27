# HackerRank: Image Segmentation 2
# https://www.hackerrank.com/challenges/dip-image-segmentation-2/problem

img = """000110001010
111011110001
111010010010
100000000100""".split()
todo = {(r, c) for r in range(4) for c in range(12) if img[r][c] == "1"}
count = 0
while todo:
    count += 1
    stack = [todo.pop()]
    while stack:
        r, c = stack.pop()
        for i in (-1, 0, 1):
            for j in (-1, 0, 1):
                p = (r + i, c + j)
                if p in todo:
                    todo.remove(p)
                    stack.append(p)
print(count)
