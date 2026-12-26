# HackerRank: Utopian Tree

for _ in range(int(input())):
    h = 1
    for i in range(int(input())):
        h = h+1 if i%2 else h*2
    print(h)
