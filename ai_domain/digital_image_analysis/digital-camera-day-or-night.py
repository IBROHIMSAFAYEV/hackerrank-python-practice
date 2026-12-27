# HackerRank: Digital Camera: Day or Night
# https://www.hackerrank.com/challenges/digital-camera-day-or-night/problem

import sys
def main():
    v = [int(x) for x in sys.stdin.read().replace(",", " ").split()]
    print("day" if sum(v) / len(v) > 80 else "night")
main()
