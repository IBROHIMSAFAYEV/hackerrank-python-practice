# HackerRank: Standardize Mobile Number Using Decorators
def wrapper(f):
    def fun(l):
        f(["+91 " + n[-10:-5] + " " + n[-5:] for n in l])
    return fun
