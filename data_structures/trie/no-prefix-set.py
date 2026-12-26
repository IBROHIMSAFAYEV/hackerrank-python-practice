# HackerRank: No Prefix Set
import sys

def noPrefix(words):
    full = set()
    prefixes = set()
    for w in words:
        # w is a prefix of (or equal to) an earlier word
        bad = w in prefixes
        if not bad:
            for i in range(1, len(w) + 1):
                if w[:i] in full:
                    bad = True
                    break
        if bad:
            print('BAD SET')
            print(w)
            return
        full.add(w)
        for i in range(1, len(w) + 1):
            prefixes.add(w[:i])
    print('GOOD SET')

if __name__ == '__main__':
    data = sys.stdin.read().split()
    noPrefix(data[1:int(data[0]) + 1])
