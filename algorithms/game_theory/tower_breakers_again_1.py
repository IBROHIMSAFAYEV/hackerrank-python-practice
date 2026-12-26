# HackerRank: Tower Breakers, Again!

primes = [p for p in range(3, 1001) if all(p % q for q in range(2, int(p ** 0.5) + 1))]

def grundy(h):
    c = 0
    if h % 2 == 0:
        c = 1
        while h % 2 == 0:
            h //= 2
    for p in primes:
        if p * p > h:
            break
        while h % p == 0:
            h //= p
            c += 1
    return c + (h > 1)

for _ in range(int(input())):
    input()
    x = 0
    for h in map(int, input().split()):
        x ^= grundy(h)
    print(1 if x else 2)
