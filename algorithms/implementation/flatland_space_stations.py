# HackerRank: Flatland Space Stations
n,m = map(int,input().split())
c = sorted(map(int,input().split()))
print(max([c[0], n-1-c[-1]] + [(b-a)//2 for a,b in zip(c,c[1:])]))
