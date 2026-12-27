# HackerRank: Disambiguation: Mouse vs Mouse
# https://www.hackerrank.com/challenges/disambiguation-mouse-vs-mouse/problem

import io, re
C = '''computer comput device devices input button buttons click clicks clicked clicking scroll scrolling wheel cursor pointer pointing
keyboard keyboards usb wireless bluetooth optical laser trackball touchpad trackpad screen monitor pc laptop desktop software hardware logitech
microsoft windows apple mac macintosh gui interface user users drag dragging hover pad pads mousepad ergonomic engelbart xerox sensor dpi
gaming game games gamers driver drivers plug port ps cable cord cordless battery batteries receiver tablet joystick stylus graphical icon icons menu
web browser page link webpage window display peripheral peripherals mechanical resolution double-click right-click left-click hand wrist
move moving moved movement surface desk ball rollers invented patent inventor prototype handheld connected connect controls control
program application html javascript event press pressed pressing select selected precision technology digital'''.split()
A = '''genome gene genes genetic genetics animal animals rodent rodents rat rats tail tails species mus musculus cat cats cheese trap traps
house field wild lab laboratory embryo embryos embryonic cell cells stem strain strains mutant mutants mutation transgenic knockout protein
tissue brain liver tumor tumors cancer disease drug vaccine antibody antibodies fur ears whiskers nest nests nocturnal predator predators prey owl owls
snake snakes hawk eat eats ate eating food feed feeds seeds grain mammal mammals female females male males litter pups young born birth pregnant gestation
breeding breed population habitat human humans temperature postnatal development dna sequenced sequence chromosome chromosomes
hole kitchen ran scurried squeak squeaked squeaking caught kill killed pet pets cage mickey bite teeth weight body bodies diet
model models experiment experiments experimental biology biological research scientists blood immune infected infection virus bacteria
fear afraid cute little grey gray brown white tiny small quiet deer dormouse hantavirus plague pest pests poison fleas skin bones skeleton legs paws'''.split()
WEAK = set('move moving moved movement hand control controls connected ball small little white body food model models house field human humans game games surface user research young caught invented technology female male'.split())
C, A = set(C), set(A)
L = io.open(0, encoding='utf-8', errors='ignore').read().split('\n')
for l in L[1:int(L[0]) + 1]:
    s = 0.0
    x = l.lower()
    for w in set(re.findall(r'[a-z]+(?:-[a-z]+)?', x)):
        k = 0.4 if w in WEAK else 1.0
        if w in C: s += k
        if w in A: s -= k
        if w == 'mice': s -= 0.5
    if re.search(r'mouse (?:button|click|pad|pointer|cursor|wheel|driver|movement|event)|input device|(?:use|using|with|your) (?:a |the |your )?mouse|(?:optical|wireless|computer|mechanical|laser|usb|button) mouse|keyboard', x): s += 2
    if re.search(r'mouse (?:genome|gene|model|embryo|strain|cell|brain|tail|trap|population|liver|species)|(?:house|field|deer|wild|lab|laboratory|pet|female|male) mouse', x): s -= 2
    print('computer-mouse' if s > 0 else 'animal')
