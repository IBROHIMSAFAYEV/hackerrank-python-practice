# HackerRank: Set Mutations
# Enter your code here. Read input from STDIN. Print output to STDOUT
_, a = input(), set(input().split())
for _ in range(int(input())):
    cmd, *_ = input().split()
    b = set(input().split())
    getattr(a, cmd)(b)
print(sum(map(int, a)))
