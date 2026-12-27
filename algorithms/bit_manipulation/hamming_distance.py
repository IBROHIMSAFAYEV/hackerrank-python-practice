# HackerRank: Hamming Distance

import sys
def main():
    data = sys.stdin.read().split('\n')
    s = data[1].strip()
    n = len(s)
    tr = str.maketrans('ab', '01')
    back = str.maketrans('01', 'ab')
    # F holds char i at bit i, G is the same for the reversed string
    G = int(s.translate(tr), 2)
    F = int(s[::-1].translate(tr), 2)
    pop = bytes(bin(i).count('1') for i in range(256))
    out = []
    for line in data[3:3 + int(data[2])]:
        t = line.split()
        c = t[0]
        if c == 'H':
            i, j, k = int(t[1]) - 1, int(t[2]) - 1, int(t[3])
            x = (F >> i ^ F >> j) & ((1 << k) - 1)
            out.append(str(sum(x.to_bytes(k // 8 + 1, 'little').translate(pop))))
        elif c == 'S':
            l1, r1, l2, r2 = int(t[1]) - 1, int(t[2]), int(t[3]) - 1, int(t[4])
            la, lb, lc = r1 - l1, l2 - r1, r2 - l2
            ma, mb, mc = (1 << la) - 1, (1 << lb) - 1, (1 << lc) - 1
            old = F >> l1 & ((1 << (r2 - l1)) - 1)
            new = old >> (la + lb) | (old >> la & mb) << lc | (old & ma) << (lc + lb)
            F ^= (old ^ new) << l1
            old = G >> (n - r2) & ((1 << (r2 - l1)) - 1)
            new = old >> (lc + lb) | (old >> lc & mb) << la | (old & mc) << (la + lb)
            G ^= (old ^ new) << (n - r2)
        else:
            l, r = int(t[1]) - 1, int(t[2])
            k = r - l
            m = (1 << k) - 1
            f = F >> l & m
            g = G >> (n - r) & m
            if c == 'R':
                F ^= (f ^ g) << l
                G ^= (f ^ g) << (n - r)
            elif c == 'C':
                v = m if t[3] == 'b' else 0
                F ^= (f ^ v) << l
                G ^= (g ^ v) << (n - r)
            else:
                out.append(bin(g | 1 << k)[3:].translate(back))
    print('\n'.join(out))
main()
