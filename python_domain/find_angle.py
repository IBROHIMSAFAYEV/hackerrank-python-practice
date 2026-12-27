# HackerRank: Find Angle MBC

# Enter your code here. Read input from STDIN. Print output to STDOUT
import math; ab = int(input())
bc = int(input())
angle = math.degrees(math.atan(ab / bc))
print(str(int(angle + 0.5)) + chr(176))
