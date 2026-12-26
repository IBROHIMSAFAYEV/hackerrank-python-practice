# HackerRank: Self Balancing Tree
import sys

def main():
    data = list(map(int, sys.stdin.read().split()))
    n = data[0]
    key, left, right, height = [0], [0], [0], [-1]

    def update(v):
        height[v] = 1 + max(height[left[v]], height[right[v]])

    def rot_right(v):
        u = left[v]
        left[v] = right[u]
        right[u] = v
        update(v)
        update(u)
        return u

    def rot_left(v):
        u = right[v]
        right[v] = left[u]
        left[u] = v
        update(v)
        update(u)
        return u

    def bf(v):
        return height[left[v]] - height[right[v]]

    def insert(v, k):
        if not v:
            key.append(k)
            left.append(0)
            right.append(0)
            height.append(0)
            return len(key) - 1
        if k < key[v]:
            left[v] = insert(left[v], k)
        else:
            right[v] = insert(right[v], k)
        update(v)
        b = bf(v)
        if b > 1:
            if bf(left[v]) < 0:
                left[v] = rot_left(left[v])
            return rot_right(v)
        if b < -1:
            if bf(right[v]) > 0:
                right[v] = rot_right(right[v])
            return rot_left(v)
        return v

    root = 0
    for k in data[1:n + 2]:
        root = insert(root, k)

    ino, pre = [], []

    def walk(v):
        if v:
            s = '%d(BF=%d)' % (key[v], bf(v))
            pre.append(s)
            walk(left[v])
            ino.append(s)
            walk(right[v])

    walk(root)
    print(' '.join(ino))
    print(' '.join(pre))

main()
