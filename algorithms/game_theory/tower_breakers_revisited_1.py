# HackerRank: Tower Breakers, Revisited!

primes = [p for p in range(2, 1001) if all(p % q for q in range(2, int(p ** 0.5) + 1))]

def omega(h):
    c = 0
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
        x ^= omega(h)
    print(1 if x else 2)
