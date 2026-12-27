# HackerRank: Changing Bits

import sys
def main():
    data = sys.stdin.read().split('\n')
    n, q = map(int, data[0].split())
    a = [int(c) for c in reversed(data[1].strip())] + [0, 0]
    b = [int(c) for c in reversed(data[2].strip())] + [0, 0]
    W = 512
    blocks = [0] * (len(a) // W + 1)
    top = 0
    for i in range(len(a)):
        if a[i] == b[i]:
            blocks[i // W] |= 1 << (i % W)
    for i, v in enumerate(blocks):
        if v:
            top |= 1 << i
    out = []
    for line in data[3:3 + q]:
        t = line.split()
        i = int(t[1])
        w, o = divmod(i, W)
        if t[0] == 'get_c':
            m = blocks[w] & ((1 << o) - 1)
            if not m:
                w = (top & ((1 << w) - 1)).bit_length() - 1
                m = blocks[w] if w >= 0 else 0
            carry = a[w * W + m.bit_length() - 1] if m else 0
            out.append(str(a[i] ^ b[i] ^ carry))
        else:
            arr = a if t[0] == 'set_a' else b
            x = int(t[2])
            if arr[i] != x:
                arr[i] = x
                blocks[w] ^= 1 << o
                if blocks[w]:
                    top |= 1 << w
                else:
                    top &= ~(1 << w)
    print(''.join(out))
main()
