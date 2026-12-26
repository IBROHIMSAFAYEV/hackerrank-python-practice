# HackerRank: Validating UID

# Enter your code here. Read input from STDIN. Print output to STDOUT
import re
for _ in range(int(input())):
    uid = input()
    try:
        assert len(uid) == 10
        assert uid.isalnum()
        assert len(re.findall(r'[A-Z]', uid)) >= 2
        assert len(re.findall(r'[0-9]', uid)) >= 3
        assert not re.search(r'(.).*\1', uid)
        print('Valid')
    except AssertionError:
        print('Invalid')
