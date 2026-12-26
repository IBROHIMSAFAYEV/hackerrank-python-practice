# HackerRank: Number Line Jumps

a,v,b,w = map(int,input().split())
print('YES' if v>w and (b-a)%(v-w)==0 else 'NO')
