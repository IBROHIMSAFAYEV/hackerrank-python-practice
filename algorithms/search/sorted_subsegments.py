# HackerRank: Sorted Subsegments

import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, q, k = data[:3]
    a = data[3:3 + n]
    L = data[3 + n::2]
    R = data[4 + n::2]
    vals = sorted(set(a))

    def test(limit):
        # runs of equal bits: val[s] is the bit of the run starting at s, nxt[s] the next start
        val = [0] * (n + 1)
        nxt = [0] * (n + 1)
        words = [0] * (n // 60 + 1)
        top = [0] * (n // 3600 + 1)
        prev = -1
        last = 0
        for i in range(n):
            bit = 1 if a[i] >= limit else 0
            if bit != prev:
                nxt[last] = i
                last = i
                val[i] = bit
                words[i // 60] |= 1 << (i % 60)
                prev = bit
        nxt[last] = n
        for w in range(len(words)):
            if words[w]:
                top[w // 60] |= 1 << (w % 60)

        def find(i):
            w = i // 60
            m = words[w] & ((2 << (i % 60)) - 1)
            if not m:
                t = w // 60
                m = top[t] & ((1 << (w % 60)) - 1)
                while not m:
                    t -= 1
                    m = top[t]
                w = t * 60 + m.bit_length() - 1
                m = words[w]
            return w * 60 + m.bit_length() - 1

        def insert(i):
            w = i // 60
            words[w] |= 1 << (i % 60)
            top[w // 60] |= 1 << (w % 60)

        for t in range(q):
            l = L[t]
            r = R[t] + 1
            s = find(l)
            e = nxt[s]
            if e >= r:
                continue
            if s < l:
                nxt[s] = l
                val[l] = val[s]
                nxt[l] = e
                insert(l)
                s = l
            ones = 0
            while s < r:
                e = nxt[s]
                b = val[s]
                if e > r:
                    val[r] = b
                    nxt[r] = e
                    insert(r)
                    e = r
                if b:
                    ones += e - s
                if s != l:
                    w = s // 60
                    words[w] ^= 1 << (s % 60)
                    if not words[w]:
                        top[w // 60] ^= 1 << (w % 60)
                s = e
            mid = r - ones
            if mid == l or mid == r:
                val[l] = 1 if ones else 0
                nxt[l] = r
            else:
                val[l] = 0
                nxt[l] = mid
                val[mid] = 1
                nxt[mid] = r
                insert(mid)
        return val[find(k)]

    lo, hi = 0, len(vals) - 1
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if test(vals[mid]):
            lo = mid
        else:
            hi = mid - 1
    print(vals[lo])

main()
