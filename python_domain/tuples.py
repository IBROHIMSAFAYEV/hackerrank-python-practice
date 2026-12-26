# Note: Python 2 syntax — tuple hash() changed in Python 3.8, so this
# only matches HackerRank's expected output under the old Python 2 algorithm.
if __name__ == '__main__':
    n = int(raw_input())
    integer_list = map(int, raw_input().split())
    print hash(tuple(integer_list))
