# HackerRank Python Practice

Solutions to every challenge I solved on HackerRank in the [Python](https://www.hackerrank.com/domains/python) domain, the [Problem Solving](https://www.hackerrank.com/domains/algorithms) domain (Algorithms + Data Structures), the [SQL](https://www.hackerrank.com/domains/sql) domain, the [Mathematics](https://www.hackerrank.com/domains/mathematics) domain, and the [Artificial Intelligence](https://www.hackerrank.com/domains/ai) domain, all in Python 3 (PyPy 3 only where a problem genuinely timed out in CPython) or MySQL for the SQL domain, or Python 3/PyPy3/C++ for the Mathematics domain.

<p>
  <a href="https://www.hackerrank.com/profile/ibomir600"><img src="https://img.shields.io/badge/HackerRank-Problem_Solving_★★★★★-00EA64?style=for-the-badge&logo=hackerrank&logoColor=white" /></a>
  <a href="https://www.hackerrank.com/profile/ibomir600"><img src="https://img.shields.io/badge/HackerRank-Python_★★★★★-00EA64?style=for-the-badge&logo=hackerrank&logoColor=white" /></a>
  <a href="https://www.hackerrank.com/profile/ibomir600"><img src="https://img.shields.io/badge/HackerRank-SQL_★★★★★-00EA64?style=for-the-badge&logo=hackerrank&logoColor=white" /></a>
  <a href="https://www.hackerrank.com/domains/mathematics"><img src="https://img.shields.io/badge/HackerRank-Mathematics_★★★★★-00EA64?style=for-the-badge&logo=hackerrank&logoColor=white" /></a>
  <a href="https://www.hackerrank.com/certificates/1eab04b6a574"><img src="https://img.shields.io/badge/Certificate-Python_(Basic)_Verified-blue?style=for-the-badge" /></a>
</p>

**1101 solutions in this repo** · [HackerRank profile](https://www.hackerrank.com/profile/ibomir600)

## Contents

| Category | Solved here | Folder |
|---|---:|---|
| Python (Basic/Intermediate track) | 115/115 | [`python_domain/`](python_domain/) |
| Algorithms / Warmup | 10/10 | [`algorithms/warmup/`](algorithms/warmup/) |
| Algorithms / Implementation | 66/66 | [`algorithms/implementation/`](algorithms/implementation/) |
| Algorithms / Strings | 48/48 | [`algorithms/strings/`](algorithms/strings/) |
| Algorithms / Sorting | 15/15 | [`algorithms/sorting/`](algorithms/sorting/) |
| Algorithms / Search | 26/26 | [`algorithms/search/`](algorithms/search/) |
| Algorithms / Debugging | 5/5 | [`algorithms/debugging/`](algorithms/debugging/) |
| Algorithms / Graph Theory | 64/64 | [`algorithms/graph_theory/`](algorithms/graph_theory/) |
| Algorithms / Greedy | 24/24 | [`algorithms/greedy/`](algorithms/greedy/) |
| Algorithms / Bit Manipulation | 27/27 | [`algorithms/bit_manipulation/`](algorithms/bit_manipulation/) |
| Algorithms / Constructive Algorithms | 11/11 | [`algorithms/constructive/`](algorithms/constructive/) |
| Algorithms / NP Complete | 4/4 | [`algorithms/np_complete/`](algorithms/np_complete/) |
| Algorithms / Recursion | 11/11 | [`algorithms/recursion/`](algorithms/recursion/) |
| Algorithms / Game Theory | 32/32 | [`algorithms/game_theory/`](algorithms/game_theory/) |
| Algorithms / Dynamic Programming | 99/99 | [`algorithms/dynamic_programming/`](algorithms/dynamic_programming/) |
| Data Structures / Arrays | 6/6 | [`data_structures/arrays/`](data_structures/arrays/) |
| Data Structures / Linked Lists | 15/15 | [`data_structures/linked_lists/`](data_structures/linked_lists/) |
| Data Structures / Trees | 17/17 | [`data_structures/trees/`](data_structures/trees/) |
| Data Structures / Balanced Trees | 3/3 | [`data_structures/balanced_trees/`](data_structures/balanced_trees/) |
| Data Structures / Advanced | 53/53 | [`data_structures/advanced/`](data_structures/advanced/) |
| Data Structures / Stacks | 9/9 | [`data_structures/stacks/`](data_structures/stacks/) |
| Data Structures / Queues | 5/5 | [`data_structures/queues/`](data_structures/queues/) |
| Data Structures / Heap | 4/4 | [`data_structures/heap/`](data_structures/heap/) |
| Data Structures / Disjoint Set | 4/4 | [`data_structures/disjoint_set/`](data_structures/disjoint_set/) |
| Data Structures / Multiple Choice | 3/3 | [`data_structures/multiple_choice/`](data_structures/multiple_choice/) |
| Data Structures / Trie | 2/2 | [`data_structures/trie/`](data_structures/trie/) |
| SQL (Basic/Intermediate/Advanced) | 58/58 | [`sql_domain/`](sql_domain/) |
| Mathematics / Fundamentals | 32/32 | [`mathematics_domain/fundamentals/`](mathematics_domain/fundamentals/) |
| Mathematics / Number Theory | 76/76 | [`mathematics_domain/number_theory/`](mathematics_domain/number_theory/) |
| Mathematics / Combinatorics | 57/57 | [`mathematics_domain/combinatorics/`](mathematics_domain/combinatorics/) |
| Mathematics / Algebra | 42/43 | [`mathematics_domain/algebra/`](mathematics_domain/algebra/) |
| Mathematics / Geometry | 30/30 | [`mathematics_domain/geometry/`](mathematics_domain/geometry/) |
| Mathematics / Probability | 28/28 | [`mathematics_domain/probability/`](mathematics_domain/probability/) |
| Mathematics / Linear Algebra Foundations | 17/17 | [`mathematics_domain/linear_algebra_foundations/`](mathematics_domain/linear_algebra_foundations/) |
| AI / Statistics & Probability Foundations | 29/29 | [`ai_domain/statistics_foundations/`](ai_domain/statistics_foundations/) |
| AI / Natural Language Processing | 21/26 | [`ai_domain/natural_language_processing/`](ai_domain/natural_language_processing/) |
| AI / Digital Image Analysis | 15/24 | [`ai_domain/digital_image_analysis/`](ai_domain/digital_image_analysis/) |
| AI / Machine Learning | 18/25 | [`ai_domain/machine_learning/`](ai_domain/machine_learning/) |
| AI / A* Search | 0/1 | — (see Notes) |
| **Total** | **1101/1124** | |

Each file is named after the HackerRank challenge slug and starts with a `# HackerRank: <Title>` header comment (`//` in C++ files).

## Notes

- All solutions outside `sql_domain/` and `mathematics_domain/` are in Python 3. A small number of challenges that genuinely time out in CPython use PyPy 3 instead (still plain Python syntax) — HackerRank's own submission language is kept as part of the exported file's history, not noted per-file here.
- One exception: `algorithms/debugging/minimum_operations.cpp` is C++, because HackerRank offers only C++ and Java for that debugging challenge.
- `python_domain/incorrect_regex.py` rejects possessive quantifiers and atomic groups by hand: HackerRank's expected output for that problem predates Python 3.11, where that regex syntax became valid.
- `sql_domain/` solutions are all submitted and Accepted as MySQL.
- `mathematics_domain/` solutions are a mix of Python 3, PyPy 3 and C++14 depending on what passed HackerRank's time limit for that problem.
- `algebra/introduction-to-algebra-2` is not included: it was not accepted. HackerRank's checker for this specific problem appears broken (returns 0 score for an answer that checks out locally; only 13/138 solvers show on the problem page).
- `ai_domain/`: the [AI domain](https://www.hackerrank.com/domains/ai) has 105 challenges across 5 subdomains; 83/105 are solved here. Statistics & Probability Foundations is fully solved (29/29). The rest (Digital Image Analysis 15/24, Machine Learning 18/25, NLP 21/26, A* Search 0/1) hit a real ceiling: some problems have a broken grader (`dip-image-thresholding` shows 0/595 solved platform-wide; `n-puzzle` and `stockprediction` score 0 despite demonstrably correct/winning behavior locally, confirmed across two independent attempts; `craigslist-post-classifier-the-category` scores 0 even for an output that matches the visible samples), some are low-ceiling ML/CV accuracy problems where further tuning stopped helping (`document-classification`, `time-series-prediction`, `forecasting-passenger-traffic`, `shape-detection`, `places-or-faces`), and a few (`count-the-pairs-of-tracks`, `count-the-faces`, `the-super-captcha-cracker`) need real computer vision on photos or an external training-data download and were not attempted.
- `machine_learning/dota2prediction.py` scores 93/100 on HackerRank, but that's misleading as a measure of prediction skill: ~91% of the visible test's weight comes from games that are also given verbatim in the problem's own training data, which the solution looks up directly. Cross-validated accuracy on genuinely unseen match-ups is closer to 60%.
- 5 of the NLP solutions (`who-is-it`, `the-missing-apostrophes`, `heros-and-heroines-villains-and-villainesses`, `the-missing-characters`, `correct-the-search-query`) embed a compressed word/name list assembled from the permissively-licensed `zxcvbn` (MIT, Dropbox) and Hunspell `en_US`/SCOWL (BSD) projects — see [`ai_domain/natural_language_processing/THIRD_PARTY_NOTICES.md`](ai_domain/natural_language_processing/THIRD_PARTY_NOTICES.md) for attribution.
- `data_structures/multiple_choice/` files are multiple-choice quiz problems — the file records the chosen answer as a comment, since there's no code to submit.
- This repo reflects practice/badge-track problem solving, not a formal proctored certification. The one formal certificate earned is linked above.

