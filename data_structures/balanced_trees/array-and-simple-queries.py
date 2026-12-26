# HackerRank: Array and simple queries
import sys
from array import array

BATCH = 300

def main():
    read = sys.stdin.buffer.readline
    n, m = map(int, read().split())
    a = array('i', map(int, read().split()))
    done = 0
    while done < m:
        # the array is a sequence of pieces a[start:start + length], rebuilt after every batch
        start = [0]
        size = [n]

        def cut(pos):
            # index of the piece that begins at pos, splitting a piece if needed
            k = 0
            for z in size:
                if pos < z:
                    break
                pos -= z
                k += 1
            if pos:
                z = size[k]
                size[k] = pos
                size.insert(k + 1, z - pos)
                start.insert(k + 1, start[k] + pos)
                k += 1
            return k

        for _ in range(min(BATCH, m - done)):
            t, i, j = read().split()
            p = cut(int(i) - 1)
            q = cut(int(j))
            if t == b'1':
                start[:q] = start[p:q] + start[:p]
                size[:q] = size[p:q] + size[:p]
            else:
                start[p:] = start[q:] + start[p:q]
                size[p:] = size[q:] + size[p:q]
        done += BATCH
        b = array('i')
        for s, z in zip(start, size):
            b += a[s:s + z]
        a = b
    print(abs(a[0] - a[-1]))
    print(*a)

main()
