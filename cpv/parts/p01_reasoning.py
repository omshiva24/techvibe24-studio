# ===================================================================================== TOPIC 1: REASONING
chapter(1, 'Topic one. Reasoning, or thinking and decision making. It gave fifteen questions in 2025, and every one of them can be done in under a minute, once you know the patterns.')

p = page('Series and Letter Positions', 1)
beat(p, '''Every reasoning question hides one rule, and your job is to find it fast. For a number series, check three things in order. First, the differences between terms. If they grow too fast, check ratios: multiply or divide. And if neither works, split the series into alternate terms, because two series may be mixed together.''',
     S(0, 'Number series: check in this order'),
     T(1, '1) differences    2) ratios (× or ÷)    3) alternate terms (two series mixed)', size=34, color='blue'),
     T(2, 'e.g.  2, 6, 12, 20, 30, ?   differences 4, 6, 8, 10  so next is +12 = [r:42]', size=32, color='black'))
beat(p, '''For a letter series, turn every letter into its position number, and it becomes a number series. A is one, B is two, all the way to Z, twenty-six. Learn the word E J O T Y: E is five, J is ten, O is fifteen, T is twenty, Y is twenty-five. From these, you can find any letter in a second.''',
     S(4, 'Letter series: turn letters into numbers'),
     Tab(180, L(5) - 6, [120] * 13, 46, [list('ABCDEFGHIJKLM'), [str(i) for i in range(1, 14)]], color='blue', size=28, hdr=False,
         fills={(0, 4): 'yellow', (1, 4): 'yellow', (0, 9): 'yellow', (1, 9): 'yellow'}),
     Tab(180, L(5) + 104, [120] * 13, 46, [list('NOPQRSTUVWXYZ'), [str(i) for i in range(14, 27)]], color='blue', size=28, hdr=False,
         fills={(0, 1): 'yellow', (1, 1): 'yellow', (0, 6): 'yellow', (1, 6): 'yellow', (0, 11): 'yellow', (1, 11): 'yellow'}),
     T(10, 'EJOTY:  E 5 · J 10 · O 15 · T 20 · Y 25', size=36, font='bold', color='red'))
beat(p, '''One more trick: opposite letters always add up to twenty-seven. A and Z, B and Y, C and X, and so on, up to M and N. Questions on coding and reversed alphabets use this all the time.''',
     T(12, 'Opposite letters add up to 27:  A-Z (1+26),  B-Y,  C-X  …  M-N', size=34, color='green'),
     Stamp(1500, 120, 'EJOTY', rot=-6))

p = page('Analogies, Odd One Out and Syllogisms', 1)
beat(p, '''For an analogy, A is to B as C is to what, say the link as a full sentence, like, a door makes a bang sound. Then use the same sentence for C. For odd one out, find the group that three of them share. Three verbs and one noun. Three birds and one insect.''',
     *Bul(0, 'Analogy  A : B :: C : ?   say the link as a sentence, then apply it to C'),
     *Bul(1, 'Odd one out: find the group that three items share'),
     *Bul(2, 'Coding: compare letter positions; look for a shift, a reversal, or swapped halves'))
beat(p, '''For syllogisms, draw circles. A conclusion follows only if it is true in every possible drawing. And remember these conversions. All A are B only gives, some B are A. No A is B gives, no B is A. Some A are B gives, some B are A.''',
     S(4, 'Syllogism: draw circles. True in EVERY drawing = it follows.'),
     Tab(180, L(5) - 6, [560, 560], 52, [['Statement', 'Converts to'], ['All A are B', 'Some B are A  (only!)'], ['No A is B', 'No B is A'], ['Some A are B', 'Some B are A']],
         color='blue', size=30, colors={(1, 1): 'red'}, fills={(0, 0): 'sky', (0, 1): 'sky'}))
beat(p, '''For blood relations, draw a family tree: plus for male, minus for female, a horizontal line for a couple, and a vertical line for parent and child. And for counting figures, count small shapes first, then the shapes made of two, three and four small pieces.''',
     *Bul(10, 'Blood relations: family tree  (+ male, − female, ― couple, | parent-child)'),
     *Bul(11, 'Counting triangles: small ones first, then made of 2, 3, 4 pieces, then add'),
     Stamp(1500, 120, 'DRAW IT', rot=-6))

p = page('PYQ 2026: The Missing Number', 1)
beat(p, '''Our first previous year question, from 2026. Find the missing number: two forty, blank, one twenty, forty, ten, two. The options are one eighty, two forty, four twenty, and four eighty. Pause and try it.''',
     *Q(0, '[2026]', 'Find the missing number:', ['180', '240', '420', '480'])[0],
     Cells(300, L(4) - 20, ['240', '?', '120', '40', '10', '2'], cw=170, h=80, size=40, colors={1: 'red'}))
beat(p, '''The numbers are falling fast, so look at ratios, and work backwards from the end, where nothing is missing. Ten divided by five is two. Forty divided by four is ten. One twenty divided by three is forty. So the rule is: divide by one, two, three, four, five.''',
     Arr(895, L(4) + 80, 1065, L(4) + 80, 'green', '÷4', ly=40, curve=-40),
     Arr(1065, L(4) + 80, 1235, L(4) + 80, 'green', '÷5', ly=40, curve=-40),
     Arr(725, L(4) + 80, 895, L(4) + 80, 'green', '÷3', ly=40, curve=-40),
     T(8, 'Work backwards: 10 ÷ 5 = 2,  40 ÷ 4 = 10,  120 ÷ 3 = 40', size=34, color='blue'))
beat(p, '''Then the missing number divided by two must be one twenty, so it's two forty. And the first step checks out: two forty divided by one is two forty. The answer is option two, two forty.''',
     Arr(385, L(4) + 80, 555, L(4) + 80, 'green', '÷1', ly=40, curve=-40),
     Arr(555, L(4) + 80, 725, L(4) + 80, 'green', '÷2', ly=40, curve=-40),
     T(9, '? ÷ 2 = 120   so   ? = 240    (and 240 ÷ 1 = 240 fits)', size=34, color='blue'),
     *Ans(11, 'Answer: (2) 240'), Stamp(1500, 120, '÷1 ÷2 ÷3', rot=-6))

p = page('PYQs 2026 and 2025: Letter Series', 1)
beat(p, '''Next, a letter series from 2026: M, N, O, L, R, I, V, and what? The options are A, E, F and H.''',
     *Q(0, '[2026]', 'Find the next letter:', ['A', 'E', 'F', 'H'])[0],
     Cells(300, L(4) - 20, list('MNOLRIV') + ['?'], cw=110, h=70, size=36, colors={7: 'red'}),
     Cells(300, L(4) + 56, ['13', '14', '15', '12', '18', '9', '22', '?'], cw=110, h=50, size=26, color='grey'))
beat(p, '''Change letters to numbers, and the series jumps up and down, so split it into alternate letters. The odd places, M, O, R, V, are thirteen, fifteen, eighteen, twenty-two: plus two, plus three, plus four. The even places, N, L, I, are fourteen, twelve, nine: minus two, minus three. So the next step is minus four. Nine minus four is five, which is E.''',
     HL(302, L(4) - 18, 106, 66, 'pink'), HL(522, L(4) - 18, 106, 66, 'pink'), HL(742, L(4) - 18, 106, 66, 'pink'), HL(962, L(4) - 18, 106, 66, 'pink'),
     HL(412, L(4) - 18, 106, 66, 'sky'), HL(632, L(4) - 18, 106, 66, 'sky'), HL(852, L(4) - 18, 106, 66, 'sky'), HL(1072, L(4) - 18, 106, 66, 'sky'),
     T(7, '[r:Odd places]  M 13, O 15, R 18, V 22:   +2, +3, +4', size=32, color='black'),
     T(8, '[r:Even places]  N 14, L 12, I 9, ?:   −2, −3, so next −4:  9 − 4 = 5 = E', size=32, color='black'),
     *Ans(9, 'Answer: (2) E'))
beat(p, '''A similar one came in 2025, question two: A, C, F, J, and two blanks. A is one, C is three, F is six, J is ten. The gaps are two, three, four. So the next gaps are five and six. Ten plus five is fifteen, O. Fifteen plus six is twenty-one, U. The answer is O and U.''',
     T(11, '[2025 Q2]  A, C, F, J, ?, ?', size=32, font='bold', color='red'),
     T(12, '1, 3, 6, 10: gaps +2, +3, +4, so next +5, +6:  15 = O,  21 = U', size=32, color='blue'),
     *Ans(13, 'Answer: O, U'))

p = page('PYQ 2026: Syllogism', 1)
beat(p, '''A syllogism from 2026. Statements: all windows are doors. No door is a wall. Conclusion one: no window is a wall. Conclusion two: no wall is a door. Which follows?''',
     *Q(0, '[2026]', 'Statements: All windows are doors. No door is a wall.', None)[0],
     T(2, 'I. No window is a wall.     II. No wall is a door.', size=34, color='black'),
     T(3, '(1) only I   (2) only II   (3) neither   (4) both', size=32, color='blue'))
beat(p, '''Draw it. All windows are doors, so the windows circle sits inside the doors circle. No door is a wall, so the walls circle is completely outside the doors circle.''',
     Ell(260, L(5) - 10, 520, 300, None, 'blue'), T(0, 'Doors', x=470, y=L(5) + 40, size=34, color='blue'),
     Ell(380, L(5) + 90, 240, 150, 'Windows', 'green', size=30),
     Ell(880, L(5) + 40, 300, 200, 'Walls', 'red', size=34))
beat(p, '''Now check. The windows are inside doors, and the walls are outside doors, so no window can touch a wall. Conclusion one follows. And no door is a wall can be turned around: no wall is a door. So conclusion two also follows. The answer is option four, both.''',
     T(5, 'I follows: windows are inside doors,', x=1260, size=30, color='black'),
     T(6, 'walls are outside doors.', x=1260, size=30, color='black'),
     T(7, 'II follows: "No A is B" =', x=1260, size=30, color='black'),
     T(8, '"No B is A".', x=1260, size=30, color='black'),
     *Ans(12, 'Answer: (4) both follow'), Stamp(1500, 120, 'DRAW IT', rot=-6))

p = page('PYQ 2025 Q11: The Score Puzzle', 1)
beat(p, '''Question eleven of 2025. A test has sixty questions. A right answer gets four marks and a wrong answer loses one. A student attempts all sixty and scores one thirty. How many answers are wrong? Options: thirty-eight, twenty-two, twenty-one, thirty-seven.''',
     *Q(0, '[2025 Q11]', 'A test has 60 questions, +4 for right and −1 for wrong. A student attempts all and scores 130. How many are wrong?', ['38', '22', '21', '37'])[0])
beat(p, '''Let r be the number right. Then sixty minus r are wrong. Score equals four r, minus sixty minus r, which is five r minus sixty. Set it equal to one thirty: five r is one ninety, so r is thirty-eight.''',
     T(5, 'right = r,   wrong = 60 − r', size=34, color='blue'),
     T(6, '4r − (60 − r) = 130   so   5r = 190   so   r = 38', size=34, color='blue'))
beat(p, '''But careful! Thirty-eight is the number right, and it's sitting in the options as a trap. The question asks for wrong answers: sixty minus thirty-eight, which is twenty-two. Option two.''',
     T(7, 'wrong = 60 − 38 = 22', size=34, font='bold', color='black'),
     T(8, '[r:Trap:] 38 (the number right) is option 1!', size=34, color='black'),
     *Ans(10, 'Answer: (2) 22'))
beat(p, '''Here's a shortcut formula for all such questions: number right equals the score plus total questions times the penalty, divided by the marks per right answer plus the penalty. One thirty plus sixty, over five, is thirty-eight.''',
     Box(180, L(12) - 46, 1300, 76, None, 'green', fill='green'),
     T(12, 'right = (score + N × penalty) ÷ (marks + penalty) = 190 ÷ 5 = 38', x=210, size=33, font='bold', color='black'),
     Stamp(1500, 120, 'TRAP!', rot=-6))

p = page('PYQ 2025 Q14: The Alphabet Puzzle', 1)
beat(p, '''Question fourteen of 2025. The second half of the English alphabet is reversed. Which letter is seventh to the right of the twelfth letter from the left? Options: R, S, U, T.''',
     *Q(0, '[2025 Q14]', 'The second half of the alphabet is reversed. Which letter is 7th to the right of the 12th letter from the left?', ['R', 'S', 'U', 'T'])[0])
beat(p, '''Write it out. A to M stay as they are. The second half, N to Z, is reversed, so after M comes Z, Y, X, W and so on, ending with N.''',
     Cells(180, L(5) - 20, list('ABCDEFGHIJKLM') + list('ZYXWVUTSRQPON'), cw=64, h=58, size=28),
     Cells(180, L(5) + 40, [str(i) for i in range(1, 27)], cw=64, h=40, size=20, color='grey'))
beat(p, '''The twelfth letter from the left is L. Seventh to its right is position twelve plus seven, which is nineteen. Count it: thirteen is M, then Z, Y, X, W, V, and position nineteen is U. The answer is option three, U.''',
     HL(182 + 64 * 11, L(5) - 18, 60, 54, 'yellow'), HL(182 + 64 * 18, L(5) - 18, 60, 54, 'green'),
     T(9, '12th from left = L.   7th to its right = position 12 + 7 = 19 = U', size=34, color='blue'),
     *Ans(11, 'Answer: (3) U'))

p = page('PYQs: Analogies and Odd One Out', 1)
beat(p, '''Now five quick ones. 2025, question three: door is to bang as chain is to what? Bang is the sound of a door shutting hard, and the sound of a chain is a clank. Thunder is a sound too, but not a chain's sound.''',
     T(0, '[2025 Q3]  Door : Bang :: Chain : ?   (Thunder, Clinch, Tinkle, Clank)', size=32, font='bold', color='red'),
     T(1, 'Bang = sound of a door.  Sound of a chain = clank.   [g:Answer: Clank]', size=32, color='blue'))
beat(p, '''Question twelve: milk is to emulsion as butter is to what? Milk is an emulsion: liquid fat spread through water. Butter is a gel: water held inside solid fat. The answer is gel.''',
     T(3, '[2025 Q12]  Milk : Emulsion :: Butter : ?   (Aerosol, Suspension, Sol, Gel)', size=32, font='bold', color='red'),
     T(4, 'Milk = emulsion (liquid in liquid).  Butter = gel (liquid in solid).   [g:Answer: Gel]', size=32, color='blue'))
beat(p, '''Question thirteen: arrow, missile, sword, bullet. The odd one is sword, because the others are shot at a target, and a sword stays in your hand.''',
     T(6, '[2025 Q13]  Odd one out: Arrow, Missile, Sword, Bullet', size=32, font='bold', color='red'),
     T(7, 'Arrow, missile, bullet are shot; a sword stays in the hand.   [g:Answer: Sword]', size=32, color='blue'))
beat(p, '''And two from 2026. Write, read, knowledge, learn: knowledge is the odd one, because it's a noun, and the other three are verbs, actions. Crow, pigeon, parrot, butterfly: butterfly is an insect, and the others are birds.''',
     T(9, '[2026]  Odd one out: Write, Read, Knowledge, Learn', size=32, font='bold', color='red'),
     T(10, 'Knowledge is a noun; the others are verbs.   [g:Answer: Knowledge]', size=32, color='blue'),
     T(12, '[2026]  Odd one out: Crow, Pigeon, Parrot, Butterfly', size=32, font='bold', color='red'),
     T(13, 'Butterfly is an insect; the others are birds.   [g:Answer: Butterfly]', size=32, color='blue'),
     Stamp(1500, 120, '5 IN 1', rot=-6))
