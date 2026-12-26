# HackerRank: Minimum MST Graph

def solve(n, m, s):
    # Sorted MST weights w1 <= ... : the k-th one allows k - 1 extra edges
    # of its own weight.  r of the extra edges need the heaviest weight.
    extra = m - (n - 1)
    spare = s - (n - 1)  # weight to hand out above all ones
    r = max(0, extra - (n - 2) * (n - 3) // 2)

    def raised(k):
        # extra edges that grow when the k heaviest weights grow by one
        if k == 0:
            return 0
        return r + (k - 1) * (n - 3) - (k - 1) * (k - 2) // 2

    q, t = divmod(spare, n - 1)
    return m + spare + min(spare * r,
                           q * raised(n - 1) + min(raised(t), t * r))


for _ in range(int(input())):
    print(solve(*map(int, input().split())))
