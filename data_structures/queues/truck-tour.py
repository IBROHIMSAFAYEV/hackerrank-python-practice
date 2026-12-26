# HackerRank: Truck Tour
import os, sys
F = open(os.environ['OUTPUT_PATH'],'w')
data = list(map(int, sys.stdin.read().split()))
start = tank = 0
for i in range(data[0]):
    tank += data[1 + 2 * i] - data[2 + 2 * i]
    if tank < 0:
        start = i + 1
        tank = 0
print(start, file=F)
F.flush()
