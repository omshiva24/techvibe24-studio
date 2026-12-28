# ===================================================================================== PART 5: REVISION, PRACTICE, OUTRO
chapter(5, 'Part five: आपकी one-page revision sheet, और practice कैसे करनी है।')

p = page('One-Page Revision Sheet', 5)
beat(p, '''Revision sheet, इसका screenshot ले लीजिए। Sets: power set का size 2 to the power n. Subsets वाले pairs गिनने हो, तो हर element के choices गिनो और multiply करो। Finite चीज़ें countable, infinite zero one sequences uncountable.''',
     T(0, '[r:1.]  |P(A)| = 2ⁿ.    A ⊆ B ⊆ S  →  3ⁿ pairs   (count each element\'s choices, multiply)', size=30, color='black'),
     T(1, '[r:2.]  Countable: ℕ, ℤ, ℚ, finite subsets, finite strings.   Uncountable: ℝ, P(ℕ), ℕ → {0, 1}', size=30, color='black'))
beat(p, '''Relations: total 2 to the power n square. Reflexive 2 to the power n square minus n. Symmetric 2 to the power n into n plus one by 2. Antisymmetric 2 to the power n, into 3 to the power n into n minus one by 2. Empty relation trap याद रखिए। और equivalence मतलब R, S, T, जो set को partition करता है।''',
     T(3, '[r:3.]  relations 2^(n²);   reflexive 2^(n²−n);   symmetric 2^(n(n+1)/2);   antisym. 2ⁿ·3^(n(n−1)/2)', size=29, color='blue'),
     T(4, '[r:4.]  ∅: symmetric, antisymmetric, transitive, NOT reflexive.   Equivalence = R + S + T = partition', size=29, color='blue'))
beat(p, '''Functions: total n to the power m. One-to-one n factorial by n minus m factorial. Two-element set पर onto, 2 to the power m minus 2. Composition में: Onto, Outer के पास; Injective, Inner के पास.''',
     T(6, '[r:5.]  |A| = m, |B| = n:   all nᵐ;   one-to-one n!/(n−m)!;   onto {x, y}: 2ᵐ − 2', size=30, color='black'),
     T(7, '[r:6.]  g ∘ f onto ⇒ outer g onto;   g ∘ f one-to-one ⇒ inner f one-to-one.   Equal sizes ⇒ bijection', size=29, color='black'))
beat(p, '''Posets: reflexive, antisymmetric, transitive. Minimal कई, least सिर्फ एक. Lattice मतलब हर pair का LUB और GLB. Divisors में LCM और GCD, subsets में union और intersection. और total orders गिनने हो, तो हर step पर minimal element चुनो।''',
     T(9, '[r:7.]  Poset = R + A + T.   many minimal, at most ONE least', size=30, color='blue'),
     T(10, '[r:8.]  Lattice: every pair has LUB & GLB.   divisors: lcm / gcd;   subsets: ∪ / ∩', size=30, color='blue'),
     T(11, '[r:9.]  Linear extensions: pick a minimal element at each step, count the branches', size=30, color='blue'),
     Stamp(1500, 120, 'SCREENSHOT!', rot=-6))

p = page('Practise on CrackGATE CSE', 5)
beat(p, '''अब practice. CrackGATE CSE खोलिए, link description में है, और Discrete Mathematics में जाइए: 2016 से 2026 तक के सारे eighty-three PYQs, official answers के साथ, और हर option का simple explanation.''',
     ImgH(1340, 200, 760, 'app_dm.png', frame='phone'),
     T(0, 'crackgate-cse.vercel.app', size=40, font='bold', color='blue'),
     *Bul(2, 'Discrete Mathematics: all 83 PYQs (2016–2026)', size=32),
     *Bul(3, 'official answers + a simple explanation for each option', size=32))
beat(p, '''हर subject में तीन questions free हैं। पूरा subject unlock करने के लिए, किसी भी UPI app से दस रुपये, और वह चार दिन तक खुला रहता है। और नया tab भी है: पिछले पाँच साल के full papers, जिसमें GATE 2026 CS1 बिल्कुल free है।''',
     *Bul(5, '3 free questions in every subject', size=32),
     *Bul(6, '₹10 unlocks a subject for 4 days (any UPI app)', size=32),
     *Bul(7, 'New: Latest 5 Years Papers (2022–2026), 2026 CS1 free', size=32))
beat(p, '''आज का homework: आज के सोलह PYQs, solutions देखे बिना फिर से solve कीजिए। कोई गलत हो, तो video का वो part दोबारा देखिए। Chapters description में हैं।''',
     Box(180, L(10) - 46, 1060, 140, None, 'red', fill='pink'),
     T(10, 'Homework: re-solve all 16 PYQs of today', x=210, size=34, font='bold', color='black'),
     T(11, 'without the solutions. Wrong? Rewatch that part.', x=210, size=31, color='black'),
     Stamp(1100, 120, 'PRACTICE', rot=-6))

p = page('Day 2 Done! See You on Day 3', 5)
beat(p, '''Day 2 complete! आज हमने sets, relations, functions, partial orders और lattices पढ़े, और 2016 से 2026 तक के सारे सोलह PYQs solve किए।''',
     T(0, 'Day 2 done  ✓', size=46, font='bold', color='green'),
     T(1, 'sets · relations · functions · posets & lattices · all 16 PYQs (2016–2026)', size=31, color='blue'))
beat(p, '''कल, Day 3: groups और combinatorics, यानी counting, recurrences और generating functions. Video helpful लगा तो like कीजिए, TechVibe24 को subscribe कीजिए, bell icon दबाइए, और अपने GATE group में share कीजिए। और comment में बताइए: आज के सोलह में से सबसे मुश्किल question कौन सा लगा? कल मिलते हैं।''',
     Box(180, L(3) - 46, 1540, 76, None, 'blue', fill='sky'),
     T(3, 'Day 3 (30 Dec):  Groups & Combinatorics  (counting, recurrences, generating functions)', x=210, size=31, font='bold', color='black'),
     T(5, 'Like  ·  Subscribe to @TECHVIBE24  ·  Turn on the bell  ·  Share with your GATE group', size=31, color='blue'),
     T(6, 'Comment: which of the 16 PYQs was the hardest for you?', size=31, color='blue'),
     T(9, 'GATE 2027 starts 6 Feb: 38 more days of the series. Keep going!', size=38, font='bold', color='red'),
     T(14, 'Made by P Om Shiva, M.Tech CSE (2nd year), Pondicherry University  ·  Voiceover is AI-generated', size=24, color='grey'),
     Stamp(1480, 110, 'DAY 2 DONE', rot=-6))

p = page('See you on Day 3', 5, kind='outro')
beat(p, '''Day 3 में मिलते हैं।''')
