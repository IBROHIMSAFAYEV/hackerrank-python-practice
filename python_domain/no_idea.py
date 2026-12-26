# HackerRank: No Idea!

# Enter your code here. Read input from STDIN. Print output to STDOUTinput()
input()
arr = input().split()
A = set(input().split())
B = set(input().split())
happiness = 0
for x in arr:
    if x in A: happiness += 1
    elif x in B: happiness -= 1
print(happiness)
