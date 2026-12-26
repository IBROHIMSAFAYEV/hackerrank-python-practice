# HackerRank: Travel around the world

def main():
    n, c = map(int, input().split())
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))
    need = r = 0
    for t in range(2):
        for i in range(n - 1, -1, -1):
            need += b[i]
            if need > c:
                print(0)
                return
            need -= a[i]
            if need <= 0:
                need = 0
                r += t
    print(r)
main()
