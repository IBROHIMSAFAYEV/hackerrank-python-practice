# HackerRank: Re.findall() & Re.finditer()

import re
v = 'aeiouAEIOU'
c = 'qwrtypsdfghjklzxcvbnmQWRTYPSDFGHJKLZXCVBNM'
m = re.findall(r'(?<=[%s])([%s]{2,})[%s]' % (c, v, c), input())
print('\n'.join(m) if m else -1)
