# HackerRank: Beautiful Quadruples

def main():
    a, b, c, d = sorted(map(int, input().split()))
    cnt = [0] * 4096
    pairs = 0
    ans = 0
    for y in range(1, c + 1):
        if y <= b:
            k = min(a, y)
            for w in range(1, k + 1):
                cnt[w ^ y] += 1
            pairs += k
        ans += pairs * (d - y + 1)
        for z in range(y, d + 1):
            ans -= cnt[y ^ z]
    print(ans)

main()
