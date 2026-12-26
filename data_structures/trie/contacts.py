# HackerRank: Contacts
import os
import sys

def contacts(queries):
    count = {}
    res = []
    for op, s in queries:
        if op == 'add':
            for i in range(1, len(s) + 1):
                p = s[:i]
                count[p] = count.get(p, 0) + 1
        else:
            res.append(count.get(s, 0))
    return res

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')
    n = int(sys.stdin.readline())
    queries = [sys.stdin.readline().split() for _ in range(n)]
    fptr.write('\n'.join(map(str, contacts(queries))) + '\n')
    fptr.close()
