# HackerRank: Zeros and Ones

import numpy



dims = tuple(map(int, input().split()))
print(numpy.zeros(dims, dtype=numpy.int_))
print(numpy.ones(dims, dtype=numpy.int_))
