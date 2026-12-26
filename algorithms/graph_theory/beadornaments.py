# HackerRank: Bead Ornaments

MOD = 10 ** 9 + 7

for _ in range(int(input())):
    n = int(input())
    b = list(map(int, input().split()))
    if n == 1:
        # Cayley: labelled trees on b nodes
        print(pow(b[0], max(b[0] - 2, 0), MOD))
        continue
    # trees inside every colour, times ways to join the n groups
    ans = pow(sum(b), n - 2, MOD)
    for x in b:
        ans = ans * pow(x, x - 1, MOD) % MOD
    print(ans)
