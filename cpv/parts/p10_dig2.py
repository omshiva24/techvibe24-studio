# ===================================================================================== TOPIC 10: BOOLEAN ALGEBRA AND CIRCUITS
chapter(10, 'Topic ten, the last one. Boolean algebra, logic gates and circuits. Seven digital questions in 2025, and six of the first ten questions in a 2026 paper were on flip-flops and Boolean laws.')

p = page('Boolean Laws and Logic Gates', 10)
beat(p, '''Boolean algebra is maths with only zero and one. AND gives one only if all inputs are one. OR gives one if any input is one. NOT flips the value. NAND and NOR are called universal gates, because you can build any circuit using only NANDs, or only NORs. X OR gives one when the inputs differ, and X NOR when they're the same.''',
     T(0, 'AND: 1 only if all inputs are 1     OR: 1 if any input is 1     NOT: flips', size=32, color='black'),
     T(1, 'NAND, NOR = [r:universal gates]     XOR: 1 when inputs differ     XNOR: 1 when equal', size=32, color='black'))
beat(p, '''Here are the laws. Identity: a plus zero is a. Null: a plus one is one. Idempotent: a plus a is a, not two a. Complement: a plus a bar is one. Absorption: a plus a b is a. And De Morgan: the complement of a plus b is a bar b bar, and the complement of a b is a bar plus b bar.''',
     Tab(180, L(2) + 20, [340, 460, 460], 50, [['Law', 'OR form', 'AND form'], ['Identity', 'a + 0 = a', 'a · 1 = a'], ['Null', 'a + 1 = 1', 'a · 0 = 0'],
                                             ['Idempotent', 'a + a = a', 'a · a = a'], ['Complement', "a + a' = 1", "a · a' = 0"], ['Absorption', 'a + ab = a', 'a(a + b) = a'],
                                             ['De Morgan', "(a + b)' = a'b'", "(ab)' = a' + b'"]], color='blue', size=30,
         fills={(0, c): 'sky' for c in range(3)}, colors={(3, 1): 'red'}))
beat(p, '''And one more rule you'll use all the time: a plus a bar b equals a plus b. A K map, Karnaugh map, simplifies a function. Circle groups of ones in sizes one, two, four or eight, as large as possible. Groups can wrap around the edges, and each group becomes one product term.''',
     T(10, "Useful: a + a'b = a + b", size=34, font='bold', color='red'),
     *Bul(11, 'K-map: circle 1s in groups of 1, 2, 4, 8 (as big as possible; may wrap around edges)'),
     *Bul(12, 'each group = one product term'), Stamp(1500, 120, 'LAWS', rot=-6))

p = page('Combinational vs Sequential, and Flip-Flops', 10)
beat(p, '''A combinational circuit's output depends only on its inputs right now. There's no memory and no clock: adders, multiplexers, decoders, encoders, comparators. A sequential circuit's output depends on the inputs and on what was stored before, so it has memory, usually with a clock: flip-flops, registers, counters, and a serial adder.''',
     *Bul(0, 'Combinational: output = f(present inputs). No memory. Adders, MUX, decoder, encoder'),
     *Bul(1, 'Sequential: inputs + stored state. Memory + clock. Flip-flops, registers, counters'))
beat(p, '''A multiplexer has many inputs and one output, and select lines choose which input passes. A decoder takes n inputs and switches on exactly one of two to the n outputs. A half adder gives sum a X OR b and carry a b. A full adder gives sum a X OR b X OR c, and carry a b plus b c plus c a.''',
     *Bul(3, 'MUX: many inputs → 1 output; N:1 needs log₂N select lines; from 2:1 MUXes: N − 1'),
     *Bul(4, 'Decoder: n inputs → one of 2ⁿ outputs ON'),
     T(5, 'Half adder: S = a ⊕ b, C = ab        Full adder: S = a ⊕ b ⊕ c, C = ab + bc + ca', size=32, color='black'))
beat(p, '''Now flip-flops. S R: S equals R equals one is not allowed. J K: J equals K equals one toggles. D just copies the input, so it's used in registers. And T, with T equal to one, toggles, so it's used in counters. A latch is level-triggered: it follows the input the whole time it's enabled. A flip-flop is edge-triggered: it changes only at the clock edge.''',
     Tab(180, L(6) + 10, [220, 380, 760], 50, [['Flip-flop', 'Next state Q⁺', 'Note'], ['SR', "S + R'Q", 'S = R = 1 not allowed'], ['JK', "JQ' + K'Q", 'J = K = 1 toggles'],
                                             ['D', 'D', 'copies input; used in registers'], ['T', 'T ⊕ Q', 'T = 1 toggles; used in counters']],
         color='blue', size=30, fills={(0, c): 'sky' for c in range(3)}),
     T(12, 'Latch: level-triggered (follows input while enabled)    Flip-flop: edge-triggered', size=31, color='red'))
beat(p, '''The race-around condition happens in a J K flip-flop with J equals K equals one, when the clock pulse lasts longer than the gate delay. The output keeps toggling. Master-slave or edge-triggered designs fix it. And for counters: mod N needs ceiling of log N flip-flops. A ring counter with n flip-flops has n states, and a Johnson counter has two n.''',
     T(13, 'Race-around: JK, J = K = 1, long pulse → fix: master-slave.   mod-N counter: ⌈log₂N⌉ FFs;  ring n, Johnson 2n', size=27, color='black'),
     Stamp(1500, 120, 'FLIP-FLOPS', rot=-6))

p = page('PYQs 2025 Q73 and Q72', 10)
beat(p, '''2025, question seventy-three. Simplify a bar b bar plus a b plus a bar b. Options: a plus b bar, a bar plus b, a bar b bar plus b, and a plus b.''',
     *Q(0, '[2025 Q73]', "Simplify a'b' + ab + a'b.", ["a + b'", "a' + b", "a'b' + b", 'a + b'])[0])
beat(p, '''Group the a bar terms: a bar b bar plus a bar b is a bar times b bar plus b, which is just a bar. That leaves a bar plus a b. And by the rule x bar plus x y equals x bar plus y, that's a bar plus b. Option two.''',
     T(4, "a'b' + a'b = a'(b' + b) = a'", size=34, color='blue'),
     T(5, "a' + ab = a' + b      (rule: x' + xy = x' + y)", size=34, color='blue'), *Ans(6, "Answer: (2) a' + b"))
beat(p, '''Question seventy-two: what's the minimum number of two-to-one multiplexers needed to build a sixteen-to-one multiplexer? Twelve, fourteen, fifteen or sixteen? Build a tree. Eight muxes take sixteen inputs down to eight. Then four, then two, then one. Eight plus four plus two plus one is fifteen. That's always N minus one.''',
     T(8, '[2025 Q72]  Minimum 2:1 MUXes for a 16:1 MUX?  (12, 14, 15, 16)', size=32, font='bold', color='red'),
     *[Box(1000 + 90 * k, L(9) - 20, 70, 40, None, 'blue') for k in range(8)], *[Box(1045 + 180 * k, L(10) - 10, 70, 40, None, 'blue') for k in range(4)],
     *[Box(1135 + 360 * k, L(11), 70, 40, None, 'blue') for k in range(2)], Box(1315, L(12) + 10, 70, 40, None, 'red', fill='pink'),
     T(9, '16 → 8 → 4 → 2 → 1', size=34, color='blue'), T(10, '8 + 4 + 2 + 1 = 15 = N − 1', size=34, color='blue'),
     *Ans(12, 'Answer: (3) 15'))

p = page('PYQs 2026: Flip-Flop Rapid Fire', 10)
beat(p, '''Now the 2026 rapid fire. Which is not a property of Boolean algebra? a plus a equals two a. There's no two in Boolean algebra. The idempotent law says a plus a equals a.''',
     T(0, "[2026]  Not a Boolean property?   →  a + a = 2a   (idempotent: a + a = a)", size=32, font='bold', color='red'))
beat(p, '''Classify: serial adder, parallel adder, B C D to seven-segment decoder, priority encoder. The serial adder is sequential, because it adds one bit pair per clock and must remember the carry. The other three are combinational.''',
     T(2, '[2026]  Serial adder = SEQUENTIAL (remembers the carry)', size=32, font='bold', color='red'),
     T(3, 'parallel adder, BCD-to-7-segment decoder, priority encoder = combinational', size=32, color='blue'))
beat(p, '''A flip-flop has Q equals zero. What's this state called? Reset, also called clear. Q equals one is the set state. Which flip-flop avoids the race-around condition? The master-slave J K. The master takes the input while the clock is high, and the slave copies it only when the clock goes low.''',
     T(5, '[2026]  Q = 0 is the RESET (clear) state;  Q = 1 is SET', size=32, font='bold', color='red'),
     T(7, '[2026]  Avoids race-around → MASTER-SLAVE JK flip-flop', size=32, font='bold', color='red'),
     T(8, 'master follows input while clock is high; slave copies when clock goes low', size=32, color='blue'))
beat(p, '''Which device is level-sensitive, with an output that follows the input while it's enabled? The D latch. A D flip-flop would change only at the clock edge. And how many clock pulses to serially load and then unload a four-bit shift register? Seven. Loading takes four. By then the first bit is already at the output, so three more pulses bring out the rest.''',
     T(10, '[2026]  Level-sensitive, output follows input while enabled → D LATCH', size=32, font='bold', color='red'),
     T(12, '[2026]  Pulses to load + unload a 4-bit shift register serially → 7', size=32, font='bold', color='red'),
     T(13, 'load 4; the first bit is already at the output; 3 more bring out the rest: 4 + 3 = 7', size=32, color='blue'),
     Stamp(1500, 120, '6 IN 1', rot=-6))

p = page('PYQ 2025 Q68 and a K-Map Practice', 10)
beat(p, '''Question sixty-eight asked which statements about combinational and sequential circuits are true. Combinational outputs depend only on present inputs, and need no memory or clock. Sequential outputs depend on present inputs and past state, so they need memory, flip-flops, usually with a clock.''',
     T(0, '[2025 Q68]  Which statements about combinational and sequential circuits are true?', size=31, font='bold', color='red'),
     T(1, 'Combinational: present inputs only; no memory, no clock.', size=32, color='blue'),
     T(2, 'Sequential: present inputs + past state; memory (flip-flops), usually a clock.', size=32, color='blue'))
beat(p, '''Now a K map practice. Simplify F of A B C equals sigma of minterms zero, two, four, five, six. Draw the map: A down the side, B C across the top, in Gray code order: zero zero, zero one, one one, one zero.''',
     T(4, '[Practice]  F(A, B, C) = Σm(0, 2, 4, 5, 6)', size=34, font='bold', color='green'),
     Tab(300, L(5) + 10, [150, 150, 150, 150, 150], 66, [['A \\ BC', '00', '01', '11', '10'], ['0', '1', '0', '0', '1'], ['1', '1', '1', '0', '1']],
         color='blue', size=34, fills={(0, c): 'sky' for c in range(5)}, colors={(1, 1): 'red', (1, 4): 'red', (2, 1): 'red', (2, 2): 'red', (2, 4): 'red'}))
beat(p, '''Minterms zero, two, four and six all have C equal to zero. They're the first and last columns, which wrap around, so together they make a group of four: C bar. Minterms four and five, one zero zero and one zero one, make a pair in the bottom row: A B bar. So F equals C bar plus A B bar.''',
     HL(452, L(5) + 78, 146, 128, 'yellow'), HL(902, L(5) + 78, 146, 128, 'yellow'), HL(452, L(5) + 146, 296, 60, 'pink'),
     T(7, "yellow (wraps around): C'", x=1100, size=32, color='black'), T(8, "pink: AB'", x=1100, size=32, color='black'),
     *Ans(11, "Answer: F = C' + AB'"))
beat(p, '''And one last practice: how many flip-flops does a mod-ten counter need? Two cubed is eight, too few states. Two to the four is sixteen, enough. So four flip-flops.''',
     T(13, "[Practice]  mod-10 counter: 2³ = 8 < 10 ≤ 16 = 2⁴  →  4 flip-flops", size=32, font='bold', color='green'),
     Stamp(1500, 120, 'K-MAP', rot=-6))
