# HackerRank: Real Estate Broker

import sys
from bisect import bisect_left, insort


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, m = data[0], data[1]
    pairs = list(zip(data[2::2], data[3::2]))
    clients = pairs[:n]
    houses = sorted(pairs[n:n + m])
    clients.sort()
    # Houses by increasing area; each takes the eligible client with
    # the smallest budget that still covers the price.
    budgets = []
    i = 0
    sold = 0
    for area, price in houses:
        while i < n and clients[i][0] < area:
            insort(budgets, clients[i][1])
            i += 1
        j = bisect_left(budgets, price)
        if j < len(budgets):
            budgets.pop(j)
            sold += 1
    print(sold)


main()
