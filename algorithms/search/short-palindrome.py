# HackerRank: Short Palindrome

def main():
    # 26 counters of 64 bits are packed in one integer, indexed by the outer letter
    mask = (1 << 64) - 1
    single = 0
    pair = [0] * 26
    triple = 0
    total = 0
    for ch in input().strip().encode():
        c = ch - 97
        shift = c << 6
        total += (triple >> shift) & mask
        triple += pair[c]
        pair[c] += single
        single += 1 << shift
    print(total % (10 ** 9 + 7))

main()
