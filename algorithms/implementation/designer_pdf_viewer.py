# HackerRank: Designer PDF Viewer

h = list(map(int,input().split()))
w = input().strip()
print(len(w)*max(h[ord(c)-97] for c in w))
