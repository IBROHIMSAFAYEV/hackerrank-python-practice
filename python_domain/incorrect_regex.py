# HackerRank: Incorrect Regex

import re


def newer_syntax(p):
    # possessive quantifiers and atomic groups: valid only since Python 3.11
    i, n, in_class, prev_q = 0, len(p), False, False
    while i < n:
        c = p[i]
        if c == '\\':
            i += 2
            prev_q = False
            continue
        if in_class:
            in_class = c != ']'
            i += 1
            prev_q = False
            continue
        if c == '[':
            in_class = True
            i += 1
            if i < n and p[i] == '^':
                i += 1
            if i < n and p[i] == ']':
                i += 1
            prev_q = False
            continue
        if p.startswith('(?>', i):
            return True
        if c == '+' and prev_q:
            return True
        m = re.match(r'\{\d*(,\d*)?\}', p[i:]) if c == '{' else None
        if m and any(ch.isdigit() for ch in m.group()):
            i += m.end()
            prev_q = True
            continue
        prev_q = c in '*+?'
        i += 1
    return False


for _ in range(int(input())):
    s = input()
    try:
        re.compile(s)
        print(not newer_syntax(s))
    except re.error:
        print(False)
