# Third-party data notice

Five solutions in this folder (`who-is-it.py`, `the-missing-apostrophes.py`,
`heros-and-heroines-villains-and-villainesses.py`, `the-missing-characters.py`,
`correct-the-search-query.py`) embed a compressed word/name list used for
heuristics such as gender guessing, spell-checking and search-query correction.
That data was assembled from two upstream open-source sources:

- **zxcvbn** word-frequency and name lists — © Dropbox, Inc., [MIT License](https://github.com/dropbox/zxcvbn/blob/master/LICENSE.txt).
  Source: <https://github.com/dropbox/zxcvbn>.
- **Hunspell `en_US` spelling dictionary**, derived from SCOWL — BSD-style license.
  Source: <https://github.com/hunspell/hunspell>, word list background at
  <https://wordlist.aspell.net/>.

Both sources are permissively licensed (MIT / BSD) and allow redistribution
with attribution, which this notice provides. No code or data from either
project is claimed as original work of this repository; only the small
Python wrapper functions that decode and use the embedded list are original.
