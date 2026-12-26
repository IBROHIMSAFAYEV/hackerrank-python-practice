# HackerRank: The Prime Game

# grundy values repeat with period 9: 0 0 1 1 2 2 3 3 4
for _ in range(int(input())):
    input()
    x = 0
    for v in map(int, input().split()):
        x ^= v % 9 // 2
    print('Manasa' if x else 'Sandy')
