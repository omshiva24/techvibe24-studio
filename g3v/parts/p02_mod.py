# ===================================================================================== PART 2: POWERS MOD n
chapter(2, 'Part two: powers mod n. छोटा part, दो PYQs, और एक trick जो exam में बहुत time बचाती है।')

p = page('Powers mod n: Find the Cycle', 2)
beat(p, '''किसी number की powers के remainders, एक cycle में repeat होते हैं। जैसे 2 की powers, mod 7: 2, 4, 1, फिर 2, 4, 1. Cycle की length 3.''',
     T(0, 'Remainders of powers REPEAT:', size=34, font='bold', color='black'),
     T(1, '2¹, 2², 2³, 2⁴, 2⁵, 2⁶  (mod 7)   →   2, 4, 1, 2, 4, 1   →  cycle length 3', size=32, color='blue'))
beat(p, '''Method: सबसे छोटा k ढूंढो जिसके लिए a to the k, mod n में 1 आए। फिर बड़ी power को k से divide करो, बस remainder वाली power चाहिए। 2 to the 100, mod 7: 100 बराबर 3 into 33 plus 1, तो answer 2 to the 1, यानी 2.''',
     T(3, 'Method:  find the smallest k with  aᵏ ≡ 1 (mod n),   then   aᴺ ≡ a^(N mod k)', size=32, font='bold', color='black'),
     T(4, 'e.g.  2¹⁰⁰ (mod 7):   100 = 3·33 + 1   →   2¹ = 2', size=32, color='green'))
beat(p, '''Fermat का little theorem: p prime हो, और a, p का multiple न हो, तो a to the p minus 1, mod p में 1 होता है। यह groups से ही आता है: 1 से p minus 1 तक के remainders, multiplication mod p के साथ, size p minus 1 का group बनाते हैं, और Lagrange कहता है element का order, group size को divide करता है।''',
     Box(180, L(6) - 46, 1540, 140, None, 'red', fill='pink'),
     T(6, "Fermat:   p prime,  p ∤ a   ⇒   a^(p−1) ≡ 1 (mod p)", x=210, size=36, font='bold', color='red'),
     T(7, '(why: {1, ..., p−1} under × mod p is a group of size p−1;  Lagrange)', x=210, size=29, color='black'))
beat(p, '''एक और shortcut: अगर कहीं minus 1 मिल जाए, तो उसका double तुरंत 1 देगा। और बड़े number को negative remainder से replace कर सकते हो, जैसे mod 17 में 13 को minus 4 लिखो।''',
     T(9, '(−1) shortcut:   aᵏ ≡ −1   ⇒   a²ᵏ ≡ 1', size=33, font='bold', color='green'),
     T(10, 'Use negative remainders:   13 ≡ −4 (mod 17)', size=32, color='blue'),
     Stamp(1500, 120, 'CYCLE', rot=-6))

# ---------------------------------------------------------------- PYQ 9
p, n = qinline(9, 'GATE 2019, Q31 · 1 mark', 'CS-2019-Q31.png', '''GATE 2019. 3 to the power 51, mod 5 कितना है? Pause कीजिए।''', 2, maxh=90)
beat(p, '''3 की powers mod 5: 3, 9 यानी 4, 27 यानी 2, 81 यानी 1. Cycle length 4, जो Fermat से भी आता है, 5 minus 1. 51 बराबर 4 into 12 plus 3. तो 3 cube, 27, mod 5 में 2.''',
     T(n, '3¹ ≡ 3,   3² ≡ 4,   3³ ≡ 2,   3⁴ ≡ 1  (mod 5)      cycle length 4  (= 5 − 1, Fermat)', size=31, color='blue'),
     T(n + 1, '51 = 4·12 + 3   ⇒   3⁵¹ ≡ 3³ = 27 ≡ 2', size=34, font='bold', color='blue'),
     *Ans(n + 3, 'Answer: 2'),
     Stamp(1500, 120, 'NAT', rot=-6))

# ---------------------------------------------------------------- PYQ 10
p, n = qinline(10, 'GATE 2016 Set 2, Q39 · 2 marks', 'CS-2016-S2-Q39.png', '''GATE 2016 set 2, दो marks. 13 to the power 99, mod 17, zero से 16 के बीच. Pause कीजिए।''', 2, maxh=90)
beat(p, '''13, mod 17 में minus 4 है। Square करो: 16, यानी minus 1. Minus 1 मिल गया! तो 13 to the 4, बराबर 1. Cycle length 4.''',
     T(n, '13 ≡ −4   ⇒   13² ≡ 16 ≡ −1   ⇒   13⁴ ≡ 1   (mod 17)', size=34, color='blue'))
beat(p, '''99 बराबर 4 into 24 plus 3. तो 13 cube चाहिए: 13 square into 13, यानी minus 1 into 13, minus 13, जो mod 17 में 4 है। Answer 4.''',
     T(n + 1, '99 = 4·24 + 3   ⇒   13⁹⁹ ≡ 13³ = 13²·13 ≡ (−1)·13 = −13 ≡ 4', size=34, font='bold', color='blue'),
     *Ans(n + 3, 'Answer: 4'),
     Stamp(1500, 120, '2 MARKS', rot=-6))
