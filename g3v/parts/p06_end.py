# ===================================================================================== PART 6: REVISION, PRACTICE, OUTRO
chapter(6, 'Part six: आपकी one-page revision sheet, और practice कैसे करनी है।')

p = page('One-Page Revision Sheet', 6)
beat(p, '''Revision sheet, इसका screenshot ले लीजिए। Groups: सीढ़ी याद रखिए, semigroup, monoid, group, abelian. Symmetric difference में identity empty set, और हर set अपना inverse. Abelian shortcuts, और Lagrange: subgroup का size, group size को divide करता है।''',
     T(0, '[r:1.]  closure → +assoc. semigroup → +identity monoid → +inverse group → +commutative abelian', size=28, color='black'),
     T(1, '[r:2.]  Δ: identity ∅, A⁻¹ = A.   Zₙ: inverse n − x;  self-inverse ⟺ 2x ≡ 0 (mod n)', size=28, color='black'),
     T(2, '[r:3.]  x² = e or (xy)² = x²y² ⇒ abelian;  order ≤ 5 ⇒ abelian;  prime order ⇒ cyclic', size=28, color='black'),
     T(3, '[r:4.]  Lagrange: |H| divides |G|.   Largest proper subgroup ≤ n / (smallest prime factor)', size=28, color='black'))
beat(p, '''Powers mod n: वो k ढूंढो जिससे 1 आए, Fermat, और minus 1 trick. Counting: चार choose formulas, stars and bars, identical bins में list करो, at least one के लिए उल्टा गिनो, inclusion-exclusion, और derangements 0, 1, 2, 9, 44.''',
     T(5, '[r:5.]  find k with aᵏ ≡ 1, reduce the power mod k;  Fermat a^(p−1) ≡ 1;  aᵏ ≡ −1 ⇒ a²ᵏ ≡ 1', size=28, color='blue'),
     T(6, '[r:6.]  nʳ,  n!/(n−r)!,  C(n, r),  C(n+r−1, r);  stars & bars C(n+k−1, k−1);  identical bins: list', size=28, color='blue'),
     T(7, '[r:7.]  at least one = total − none;  incl.–excl.;  onto Σ(−1)ᵏC(n,k)(n−k)ᵐ;  Dₙ: 0, 1, 2, 9, 44', size=28, color='blue'))
beat(p, '''Recurrences: last step देखो, Fibonacci पहचानो, characteristic equation, और unrolling. Generating functions: चार series, x to the m से shift, और options में पहले coefficients मिलाओ।''',
     T(9, '[r:8.]  recurrence: split by the LAST step;  r² = c₁r + c₂;  unroll with Σk, Σk²;  φ + ψ = 1, φψ = −1', size=28, color='black'),
     T(10, '[r:9.]  1/(1−x), 1/(1−ax), x/(1−x)², 1/(1−x)ᵏ ↔ C(n+k−1, k−1);  ×xᵐ shifts;  check a₀, a₁ in options', size=28, color='black'),
     Stamp(1500, 120, 'SCREENSHOT!', rot=-6))

p = page('Practise on CrackGATE CSE', 6)
beat(p, '''अब practice. CrackGATE CSE खोलिए, link description में है, और Discrete Mathematics में जाइए: 2016 से 2026 तक के सारे eighty-three PYQs, official answers के साथ, और हर option का simple explanation.''',
     ImgH(1340, 200, 760, 'app_dm.png', frame='phone'),
     T(0, 'crackgate-cse.vercel.app', size=40, font='bold', color='blue'),
     *Bul(2, 'Discrete Mathematics: all 83 PYQs (2016–2026)', size=32),
     *Bul(3, 'official answers + a simple explanation for each option', size=32))
beat(p, '''हर subject में तीन questions free हैं। पूरा subject unlock करने के लिए, किसी भी UPI app से दस रुपये, और वह चार दिन तक खुला रहता है। Latest 5 years papers वाले tab में GATE 2026 CS1 बिल्कुल free है।''',
     *Bul(5, '3 free questions in every subject', size=32),
     *Bul(6, '₹10 unlocks a subject for 4 days (any UPI app)', size=32),
     *Bul(7, 'Latest 5 Years Papers (2022–2026): 2026 CS1 free', size=32))
beat(p, '''आज का homework: आज के 27 PYQs, solutions देखे बिना फिर से solve कीजिए। कोई गलत हो, तो video का वो part दोबारा देखिए। Chapters description में हैं।''',
     Box(180, L(10) - 46, 1060, 140, None, 'red', fill='pink'),
     T(10, 'Homework: re-solve all 27 PYQs of today', x=210, size=34, font='bold', color='black'),
     T(11, 'without the solutions. Wrong? Rewatch that part.', x=210, size=31, color='black'),
     Stamp(1100, 120, 'PRACTICE', rot=-6))

p = page('Day 3 Done! See You on Day 4', 6)
beat(p, '''Day 3 complete! आज हमने groups, powers mod n, counting, recurrences और generating functions पढ़े, और 2016 से 2026 तक के सारे 27 PYQs solve किए। तीन दिन में discrete maths के 60 PYQs हो गए।''',
     T(0, 'Day 3 done  ✓', size=46, font='bold', color='green'),
     T(1, 'groups · powers mod n · counting · recurrences · generating functions · all 27 PYQs', size=30, color='blue'),
     T(2, 'Days 1–3:  17 + 16 + 27 = 60 Discrete Maths PYQs solved', size=31, font='bold', color='black'))
beat(p, '''कल, Day 4: graph theory, discrete maths का आखिरी part. Video helpful लगा तो like कीजिए, TechVibe24 को subscribe कीजिए, bell icon दबाइए, और अपने GATE group में share कीजिए। Comment में बताइए: आज के 27 में से सबसे मुश्किल question कौन सा लगा? कल मिलते हैं।''',
     Box(180, L(4) - 46, 1540, 76, None, 'blue', fill='sky'),
     T(4, 'Day 4 (31 Dec):  Graph Theory  (the last part of Discrete Maths)', x=210, size=31, font='bold', color='black'),
     T(6, 'Like  ·  Subscribe to @TECHVIBE24  ·  Turn on the bell  ·  Share with your GATE group', size=31, color='blue'),
     T(7, 'Comment: which of the 27 PYQs was the hardest for you?', size=31, color='blue'),
     T(10, 'GATE 2027 starts 6 Feb: 37 more days of the series. Keep going!', size=38, font='bold', color='red'),
     T(14, 'Made by P Om Shiva, M.Tech CSE (2nd year), Pondicherry University  ·  Voiceover is AI-generated', size=24, color='grey'),
     Stamp(1480, 110, 'DAY 3 DONE', rot=-6))

p = page('See you on Day 4', 6, kind='outro')
beat(p, '''Day 4 में मिलते हैं।''')
