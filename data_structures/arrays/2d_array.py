# HackerRank: 2D Array - DS

a = [list(map(int,input().split())) for _ in range(6)]
print(max(sum(a[i][j:j+3])+a[i+1][j+1]+sum(a[i+2][j:j+3]) for i in range(4) for j in range(4)))
