# ===================================================================================== PART 5: REVISION, PRACTICE, OUTRO
chapter(5, 'Part five: आपकी one-page revision sheet, और practice कैसे करनी है।')

p = page('One-Page Revision Sheet', 5)
beat(p, '''Revision sheet, इसका screenshot ले लीजिए। Basics: favourable by total, complement, addition rule. Independent में multiply, mutually exclusive में intersection zero.''',
     T(0, '[r:1.]  P = favourable / total;   P(Aᶜ) = 1 − P(A);   at least one = 1 − P(none)', size=28, color='black'),
     T(1, '[r:2.]  P(A ∪ B) = P(A) + P(B) − P(A ∩ B);   only A = P(A) − P(A ∩ B);   neither = 1 − P(A ∪ B)', size=28, color='black'),
     T(2, '[r:3.]  independent: P(A ∩ B) = P(A)P(B)   ≠   mutually exclusive: P(A ∩ B) = 0', size=28, color='black'))
beat(p, '''Conditional: intersection by given. Total probability: सारी branches का sum. Bayes: अपनी branch by सारी branches. Urn में हर draw पर r by r plus b, और repeat until decided में p by p plus q.''',
     T(4, '[r:4.]  P(A | B) = P(A ∩ B) / P(B);    P(A ∩ B) = P(B) · P(A | B)', size=28, color='blue'),
     T(5, '[r:5.]  total: P(B) = Σ P(Aᵢ)P(B | Aᵢ);    Bayes: P(Aᵢ | B) = (that branch) / (sum of branches)', size=28, color='blue'),
     T(6, '[r:6.]  urn (+1 same colour): any draw P(red) = r/(r + b);    repeat until decided: p/(p + q)', size=28, color='blue'))
beat(p, '''Expectation: value into probability का sum, हमेशा linear. Variance: E of X square minus mean square. Binomial: n p और n p q. Poisson: mean बराबर variance बराबर lambda.''',
     T(8, '[r:7.]  E[X] = Σ x p(x);  E[X + Y] = E[X] + E[Y] always;  E[XY] = E[X]E[Y] only if independent', size=28, color='black'),
     T(9, '[r:8.]  Var = E[X²] − (E[X])²;   Cov = E[XY] − E[X]E[Y];   Cov² ≤ Var(X)Var(Y)', size=28, color='black'),
     T(10, '[r:9.]  Binomial: np, np(1 − p), PGF (1 − p + pz)ⁿ;   Poisson: mean = Var = λ;   g′(1) = E[X]', size=28, color='black'))
beat(p, '''Continuous: area बराबर probability. Uniform में length का ratio. Exponential में e to the minus lambda t. Normal symmetric, mu से कम का chance half.''',
     T(12, '[r:10.]  PDF: total area 1, P(a ≤ X ≤ b) = ∫ₐᵇ f;   Uniform(a, b): length/(b − a), mean (a + b)/2', size=28, color='blue'),
     T(13, '[r:11.]  Exponential: mean 1/λ, P(X > t) = e⁻λᵗ;   Normal: 1/(σ√(2π)) e^(−(x−μ)²/2σ²),  P(X ≤ μ) = 1/2', size=28, color='blue'),
     Stamp(1500, 120, 'SCREENSHOT!', rot=-6))

p = page('Practise on CrackGATE CSE', 5)
beat(p, '''अब practice. CrackGATE CSE खोलिए, link description में है, और Engineering Mathematics में जाइए: 2016 से 2026 तक के सारे eighty-six PYQs, linear algebra, calculus और probability, official answers और हर option के simple explanation के साथ।''',
     ImgH(1340, 200, 760, 'app_em.png', frame='phone'),
     T(0, 'crackgate-cse.vercel.app', size=40, font='bold', color='blue'),
     *Bul(2, 'Engineering Mathematics: all 86 PYQs (2016–2026)', size=32),
     *Bul(3, 'official answers + a simple explanation for each option', size=32))
beat(p, '''हर subject में तीन questions free हैं। पूरा subject unlock करने के लिए, किसी भी UPI app से दस रुपये, और वह चार दिन तक खुला रहता है। Latest 5 years papers वाले tab में GATE 2026 CS1 बिल्कुल free है।''',
     *Bul(5, '3 free questions in every subject', size=32),
     *Bul(6, '₹10 unlocks a subject for 4 days (any UPI app)', size=32),
     *Bul(7, 'Latest 5 Years Papers (2022–2026): 2026 CS1 free', size=32))
beat(p, '''आज का homework: आज के 33 PYQs, solutions देखे बिना फिर से solve कीजिए। कोई गलत हो, तो video का वो part दोबारा देखिए। Chapters description में हैं।''',
     Box(180, L(10) - 46, 1060, 140, None, 'red', fill='pink'),
     T(10, 'Homework: re-solve all 33 PYQs of today', x=210, size=34, font='bold', color='black'),
     T(11, 'without the solutions. Wrong? Rewatch that part.', x=210, size=31, color='black'),
     Stamp(1100, 120, 'PRACTICE', rot=-6))

p = page('Engineering Maths Done! See You on Day 8', 5)
beat(p, '''Day 7 complete! Probability का 2016 से 2026 तक का हर एक PYQ हमने solve कर लिया, total 33 questions, 53 marks. और इसी के साथ पूरा engineering maths complete: linear algebra के 33, calculus के 20, और probability के 33. सारे 86 PYQs.''',
     T(0, 'Day 7 done  ✓   Probability & Statistics done  ✓', size=46, font='bold', color='green'),
     T(1, 'counting · Bayes · expectation · binomial & Poisson · uniform, exponential, normal', size=30, color='blue'),
     T(2, 'Engineering Maths complete:  33 + 20 + 33 = all 86 PYQs of 2016–2026', size=31, font='bold', color='black'))
beat(p, '''कल Day 8: digital logic. Boolean algebra, K-map से minimization, और combinational circuits. Video helpful लगा तो like कीजिए, TechVibe24 को subscribe कीजिए, bell icon दबाइए, और अपने GATE group में share कीजिए। Comment में बताइए: आज के 33 में से सबसे मुश्किल question कौन सा लगा? कल मिलते हैं।''',
     Box(180, L(4) - 46, 1540, 76, None, 'blue', fill='sky'),
     T(4, 'Day 8 (4 Jan 2027):  Digital Logic — Boolean algebra, K-maps, combinational circuits', x=210, size=30, font='bold', color='black'),
     T(6, 'Like  ·  Subscribe to @TECHVIBE24  ·  Turn on the bell  ·  Share with your GATE group', size=31, color='blue'),
     T(7, 'Comment: which of the 33 PYQs was the hardest for you?', size=31, color='blue'),
     T(10, 'GATE 2027 starts 6 Feb: 33 more days of the series. Keep going!', size=38, font='bold', color='red'),
     T(14, 'Made by P Om Shiva, M.Tech CSE (2nd year), Pondicherry University  ·  Voiceover is AI-generated', size=24, color='grey'),
     Stamp(1480, 110, 'DAY 7 DONE', rot=-6))

p = page('See you on Day 8', 5, kind='outro')
beat(p, '''Day 8 में मिलते हैं।''')
