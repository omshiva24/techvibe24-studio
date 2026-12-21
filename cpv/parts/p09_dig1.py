# ===================================================================================== TOPIC 9: NUMBER SYSTEMS, DATA REPRESENTATION, MEMORY
chapter(9, 'Topic nine. Number systems, data representation, computer arithmetic and memory. Six digital questions in 2025, plus a C R C calculation in 2026. I triple E 754 floating point was asked twice, so do not skip it.')

p = page("Number Systems, 2's Complement and Codes", 9)
beat(p, '''Computers use binary, base two. We also use octal, base eight, and hexadecimal, base sixteen. To convert binary to octal, group the bits in threes. For hex, group them in fours, starting from the binary point.''',
     T(0, 'binary (2) · octal (8) · decimal (10) · hexadecimal (16)', size=34, font='bold', color='black'),
     T(1, 'binary → octal: groups of 3       binary → hex: groups of 4   (start from the point)', size=32, color='blue'),
     T(2, 'e.g.  1101 0110₂ = D6₁₆        110 101₂ = 65₈', size=32, color='green'))
beat(p, '''Now negative numbers. Sign magnitude uses the first bit as the sign. One's complement flips every bit. Two's complement flips every bit and adds one. Computers use two's complement, because it has only one zero, and subtraction becomes plain addition. An n-bit two's complement number goes from minus two to the n minus one, up to two to the n minus one, minus one. For eight bits: minus one twenty-eight to one twenty-seven.''',
     Tab(180, L(3) + 10, [420, 520, 560], 52, [['Method', 'How', 'Zeros'], ['Sign-magnitude', 'first bit = sign', 'two (+0, −0)'],
                                              ["1's complement", 'flip every bit', 'two (+0, −0)'], ["2's complement", 'flip every bit, add 1', '[r:one] (used by computers)']],
         color='blue', size=30, fills={(0, c): 'sky' for c in range(3)}),
     T(8, "n-bit 2's complement range:  −2ⁿ⁻¹  to  2ⁿ⁻¹ − 1        8 bits: −128 to 127", size=33, font='bold', color='red'))
beat(p, '''Overflow happens when you add two numbers of the same sign and get the opposite sign: the answer didn't fit. And the codes. B C D stores each decimal digit in four bits. Gray code changes only one bit between neighbouring numbers. Excess three is B C D plus three. And ASCII uses seven bits per character.''',
     *Bul(10, 'Overflow: two numbers of the same sign give a result of the other sign'),
     *Bul(11, 'BCD: 4 bits per decimal digit · Gray: 1 bit changes between neighbours · Excess-3 = BCD + 3'),
     *Bul(12, 'Gray from binary: keep the first bit, then XOR neighbouring bits · ASCII: 7 bits'),
     Stamp(1500, 120, "2's COMP", rot=-6))

p = page('IEEE 754, Error Codes and Memory', 9)
beat(p, '''I triple E 754 stores a real number like scientific notation in binary. Single precision has thirty-two bits: one sign bit, eight exponent bits with a bias of one twenty-seven, and twenty-three fraction bits. The value is minus one to the s, times one point F, times two to the E minus one twenty-seven. Double precision uses one, eleven and fifty-two bits, with bias one thousand and twenty-three.''',
     Box(180, L(0) - 30, 90, 66, 'S', 'red', size=32, fill='pink'), Box(270, L(0) - 30, 400, 66, 'exponent E (8 bits)', 'blue', size=30, fill='sky'),
     Box(670, L(0) - 30, 1000, 66, 'fraction F (23 bits)', 'green', size=30, fill='green'),
     T(2, 'value = (−1)ˢ × 1.F × 2^(E − 127)          double: 1 + 11 + 52 bits, bias 1023', size=33, color='black'))
beat(p, '''Special patterns. Exponent all zeros and fraction zero means plus or minus zero. Exponent all ones and fraction zero means infinity. Exponent all ones and fraction not zero means NaN, which stands for not a number. It's the result of zero by zero.''',
     Tab(180, L(3) + 10, [420, 360, 620], 50, [['Exponent', 'Fraction', 'Meaning'], ['all 0s', '0', '+0 or −0'], ['all 0s', 'not 0', 'very small (denormal)'],
                                             ['all 1s', '0', '+∞ or −∞'], ['all 1s', 'not 0', 'NaN (e.g. 0/0)']], color='blue', size=30,
         fills={(0, c): 'sky' for c in range(3)}, colors={(4, 2): 'red'}))
beat(p, '''Error codes. A parity bit catches one-bit errors. C R C divides the data by a generator, using X OR arithmetic, and sends the remainder along. To detect d errors, the codewords need a distance of d plus one. To correct t errors, they need two t plus one. And a Hamming code with m data bits needs r check bits, where two to the r is at least m plus r plus one.''',
     T(9, 'detect d errors: distance ≥ d + 1        correct t errors: distance ≥ 2t + 1', size=33, font='bold', color='red'),
     T(10, 'Hamming check bits r:  2ʳ ≥ m + r + 1   (m = 7 data bits → r = 4)', size=32, color='blue'))
beat(p, '''And memory. A memory chip of two to the n by m has n address lines and m data lines. Registers are the fastest, then cache, then RAM, then the disk. Speed and cost per bit fall as you go down, and size grows. SRAM is used for cache, DRAM for main memory, and ROM, PROM, EPROM and EEPROM keep data without power.''',
     T(12, '2ⁿ × m chip: n address lines, m data lines', size=33, font='bold', color='black'),
     T(13, 'registers > cache (SRAM) > RAM (DRAM) > disk      ROM, PROM, EPROM, EEPROM: keep data without power', size=29, color='blue'),
     Stamp(1500, 120, 'IEEE 754', rot=-6))

p = page('PYQs 2025 Q74 and Q64: Memory', 9)
beat(p, '''2025, question seventy-four. How many address lines and data lines does a thirty-two K by sixteen memory need? Options: fourteen and sixteen, fifteen and sixteen, fourteen and four, fifteen and four.''',
     *Q(0, '[2025 Q74]', 'Address lines and data lines for a 32K × 16 memory?', ['(14, 16)', '(15, 16)', '(14, 4)', '(15, 4)'])[0])
beat(p, '''Thirty-two K is thirty-two times one thousand and twenty-four, which is two to the fifteen locations. So fifteen address lines. Each location holds sixteen bits, so sixteen data lines. Option two. The trap is fourteen: sixteen K would need fourteen.''',
     T(4, '32K = 32 × 1024 = 2⁵ × 2¹⁰ = 2¹⁵   →  15 address lines', size=34, color='blue'),
     T(5, 'each word = 16 bits   →  16 data lines', size=34, color='blue'), *Ans(6, 'Answer: (2) 15 address, 16 data'))
beat(p, '''Question sixty-four: order from fastest to slowest: hard disk, cache, RAM, registers. Registers sit inside the C P U, cache sits right next to it, RAM is on the motherboard, and the disk is a separate device. So: registers, cache, RAM, hard disk.''',
     T(8, '[2025 Q64]  Order fastest to slowest: hard disk, cache, RAM, registers', size=32, font='bold', color='red'),
     *Flow(180, L(9) + 10, ['registers', 'cache', 'RAM', 'hard disk'], w=300, h=70, gap=70, color='blue', size=32, fill='sky'),
     T(12, 'inside the CPU → next to the CPU → motherboard → separate device', size=30, color='green'), Stamp(1500, 120, 'ADDRESS', rot=-6))

p = page('PYQs 2025 Q67, Q70 and Q71', 9)
beat(p, '''Question sixty-seven: what minimum Hamming distance is needed to correct p errors? Two p, two p plus one, two p minus one, or two to the p? Two p plus one. Each valid codeword needs a bubble of radius p around it, and two bubbles must not touch. To only detect p errors, p plus one is enough.''',
     T(0, '[2025 Q67]  Minimum Hamming distance to CORRECT p errors?  (2p, 2p + 1, 2p − 1, 2ᵖ)', size=31, font='bold', color='red'),
     T(1, 'correct p → 2p + 1        detect p → p + 1', size=34, color='blue'), *Ans(2, 'Answer: (2) 2p + 1'))
beat(p, '''Question seventy: in I triple E 754, what is the result of NaN equals equals NaN? False, true, error, or one? False. NaN is not equal to anything, not even itself. Programs actually use this to test for NaN.''',
     T(4, '[2025 Q70]  IEEE 754: NaN == NaN ?  (false, true, error, 1)', size=31, font='bold', color='red'),
     T(5, 'NaN is not equal to anything, not even itself.', size=34, color='blue'), *Ans(6, 'Answer: (1) false'))
beat(p, '''Question seventy-one: what is true about plus zero and minus zero? They have different bit patterns, only the sign bit differs, but they compare as equal. So plus zero equals equals minus zero is true. Yet one divided by plus zero is plus infinity, and one divided by minus zero is minus infinity.''',
     T(8, '[2025 Q71]  What is true about +0 and −0 in IEEE 754?', size=31, font='bold', color='red'),
     T(9, 'different bits (sign only) · but +0 == −0 is TRUE · 1/(+0) = +∞, 1/(−0) = −∞', size=32, color='blue'),
     *Ans(10, 'Answer: different patterns, but compare equal'), Stamp(1500, 120, 'NaN ≠ NaN', rot=-6))

p = page('PYQ 2026: The CRC Calculation', 9)
beat(p, '''A 2026 numerical. Data one one zero zero zero one zero one one is sent with C R C, using the generator one zero zero one. What remainder is appended?''',
     *Q(0, '[2026]', 'Data 110001011 is sent with CRC using generator 1001. Which remainder is appended?')[0])
beat(p, '''The generator has four bits, so first append three zeros to the data. Then divide using X OR. Whenever the leading bit is one, X OR with one zero zero one, and move on. Keep going until you reach the end.''',
     *Code(L(3), ['110001011000   data + 000', '1001', '010101011000', ' 1001', '000111011000', '   1001', '000011111000', '    1001',
                  '000001101000', '     1001', '000000100000', '      1001', '000000000100   remainder = 100'], 'modulo-2 (XOR) division', w=760, size=26, gap=38))
beat(p, '''The last three bits left over are one zero zero. That's the remainder, and it's appended to the data. So the frame sent is the data followed by one zero zero. The answer is one zero zero.''',
     T(4, 'generator 4 bits → append 3 zeros', x=1020, size=30, color='blue'),
     T(5, 'XOR with 1001 whenever', x=1020, size=30, color='blue'), T(6, 'the leading bit is 1', x=1020, size=30, color='blue'),
     T(8, 'sent: 110001011 [r:100]', x=1020, size=34, font='bold', color='black'),
     *Ans(10, 'Answer: 100', x=1020), Stamp(1500, 120, 'XOR', rot=-6))

p = page("Practice: 2's Complement, Hex and IEEE 754", 9)
beat(p, '''Three practice questions. First: write minus eighteen in eight-bit two's complement. Eighteen is zero zero zero one zero zero one zero. Flip every bit: one one one zero one one zero one. Add one: one one one zero one one one zero.''',
     T(0, "[Practice]  −18 in 8-bit 2's complement", size=34, font='bold', color='green'),
     T(1, '18 = 00010010    flip → 11101101    + 1 → 11101110', size=34, color='blue'), *Ans(2, 'Answer: 11101110'))
beat(p, '''Second: convert one one zero one zero one point one zero one, binary, to decimal. Thirty-two plus sixteen plus four plus one is fifty-three, and point five plus point one two five is point six two five. So fifty-three point six two five. And one one zero one, zero one one zero, in hex: one one zero one is D, zero one one zero is six. D six.''',
     T(4, '[Practice]  (110101.101)₂ to decimal;  11010110₂ to hex', size=34, font='bold', color='green'),
     T(5, '32 + 16 + 4 + 1 = 53;   0.5 + 0.125 = 0.625        1101 | 0110 = D | 6', size=34, color='blue'),
     *Ans(6, 'Answer: 53.625 and D6'))
beat(p, '''Third: write minus six point five in single precision. Six point five is one one zero point one in binary, which is one point one zero one times two squared. The sign bit is one. The exponent is two plus one twenty-seven, one twenty-nine, which is one zero zero zero zero zero zero one. And the fraction is one zero one, followed by zeros. In hex, that's C zero D zero zero zero zero zero.''',
     T(8, '[Practice]  −6.5 in IEEE 754 single precision', size=34, font='bold', color='green'),
     T(9, '6.5 = 110.1₂ = 1.101 × 2²     sign 1,  E = 2 + 127 = 129 = 10000001,  F = 101000…', size=32, color='blue'),
     Box(180, L(10) - 20, 60, 56, '1', 'red', size=30, fill='pink'), Box(240, L(10) - 20, 260, 56, '10000001', 'blue', size=30, fill='sky'),
     Box(500, L(10) - 20, 700, 56, '10100000000000000000000', 'green', size=30, fill='green'),
     *Ans(12, 'Answer: C0D00000 (hex)'), Stamp(1500, 120, 'PRACTICE', rot=-6))
