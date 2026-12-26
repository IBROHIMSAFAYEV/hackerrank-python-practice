# HackerRank: QHEAP1
import sys
from heapq import heappush, heappop

def main():
    data = sys.stdin.read().split()
    q = int(data[0])
    p = 1
    heap = []
    alive = set()
    out = []
    for _ in range(q):
        t = data[p]
        p += 1
        if t == '3':
            while heap[0] not in alive:
                heappop(heap)
            out.append(heap[0])
        else:
            v = int(data[p])
            p += 1
            if t == '1':
                if v not in alive:
                    alive.add(v)
                    heappush(heap, v)
            else:
                alive.discard(v)
    print(*out, sep=chr(10))

main()
