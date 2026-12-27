# HackerRank: Stone Game

import os
M = 10**9 + 7
def count(c):
    # tuples q_i < c_i with xor 0
    res = 0
    for b in range(31, -1, -1):
        full = 1 << b
        dp = {(0, 0): 1}
        par = 0
        for x in c:
            low = x & (full - 1)
            nd = {}
            bit = x >> b & 1
            par ^= bit
            for (p, fr), w in dp.items():
                key = (p ^ bit, fr)
                nd[key] = (nd.get(key, 0) + w * low) % M
                if bit:
                    key = (p, 1)
                    nd[key] = (nd.get(key, 0) + w * (full if fr else 1)) % M
            dp = nd
        res += dp.get((0, 1), 0)
        if par:
            break
    return res % M
n = int(input())
p = list(map(int, input().split()))
ans = (count([x + 1 for x in p]) - count(p)) % M
print(ans, file=open(os.environ['OUTPUT_PATH'], 'w'))
