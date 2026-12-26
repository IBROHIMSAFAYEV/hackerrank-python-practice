# HackerRank: String Reduction

for _ in range(int(input())):
    s = input().strip()
    c = [s.count(x) for x in 'abc']
    if max(c) == len(s):
        print(len(s))
    else:
        # every operation flips the parity of all three counts
        print(2 if c[0] % 2 == c[1] % 2 == c[2] % 2 else 1)
