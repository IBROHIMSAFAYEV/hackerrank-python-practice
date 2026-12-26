# HackerRank: Validating Email Addresses With a Filter
import re
def fun(s):

    return bool(re.match(r'^[A-Za-z0-9_-]+@[A-Za-z0-9]+\.[A-Za-z]{1,3}$', s))
