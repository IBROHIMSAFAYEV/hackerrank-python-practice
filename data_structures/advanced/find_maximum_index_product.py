# HackerRank: Find Maximum Index Product

n = int(input())
a = list(map(int, input().split()))
L = [0]*n
R = [0]*n
st = []
for i in range(n):
    while st and a[st[-1]] <= a[i]:
        st.pop()
    L[i] = st[-1]+1 if st else 0
    st.append(i)
st = []
for i in range(n-1, -1, -1):
    while st and a[st[-1]] <= a[i]:
        st.pop()
    R[i] = st[-1]+1 if st else 0
    st.append(i)
print(max(x*y for x, y in zip(L, R)))
