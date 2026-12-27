# HackerRank: Subset Component

def main():
    n = int(input())
    d = list(map(int, input().split()))
    single = [x for x in d if x & (x - 1) == 0]
    d = [x for x in d if x & (x - 1)]

    # each state is (component masks, component count) of one subset
    states = [([], 64)]
    total = 64
    for idx, x in enumerate(d):
        last = idx == len(d) - 1
        new = []
        for comps, count in states:
            merged = x
            rest = []
            for c in comps:
                if c & x:
                    merged |= c
                    count += bin(c).count('1') - 1
                else:
                    rest.append(c)
            count -= bin(merged).count('1') - 1
            total += count
            if not last:
                rest.append(merged)
                new.append((rest, count))
        states += new
    print(total << len(single))


main()
