# HackerRank: The Minion Game
def minion_game(string):
    vowels = 'AEIOU'
    n = len(string)
    kevin = sum(n - i for i in range(n) if string[i] in vowels)
    stuart = sum(n - i for i in range(n) if string[i] not in vowels)
    if kevin > stuart: print('Kevin', kevin)
    elif stuart > kevin: print('Stuart', stuart)
    else: print('Draw')
