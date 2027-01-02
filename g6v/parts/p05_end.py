# ===================================================================================== PART 5: REVISION, PRACTICE, OUTRO
chapter(5, 'Part five: आपकी one-page revision sheet, और practice कैसे करनी है।')

p = page('One-Page Revision Sheet', 5)
beat(p, '''Revision sheet, इसका screenshot ले लीजिए। Limits: पहले value रखो. Zero by zero हो तो factor, rationalise, substitute, या L'Hopital. Standard limits याद रखो।''',
     T(0, '[r:1.]  limit: put x = a first;  0/0 → factor / rationalise / substitute (eˣ ≈ 1 + x) / L’Hôpital', size=28, color='black'),
     T(1, '[r:2.]  sin x/x → 1,  (eˣ − 1)/x → 1,  ln(1 + x)/x → 1;   L’Hôpital = f′/g′ separately, only for 0/0, ∞/∞', size=28, color='black'))
beat(p, '''Continuity: left, right और value, तीनों बराबर. Differentiability: slopes भी बराबर. Piecewise पर meet और slopes. Max of दो functions में crossing पर corner.''',
     T(3, '[r:3.]  continuous at a:  LHL = RHL = f(a);   ln(1/x) → ∞ near 0⁺', size=28, color='blue'),
     T(4, '[r:4.]  differentiable:  left slope = right slope;  differentiable ⇒ continuous, not the reverse (|x|)', size=28, color='blue'),
     T(5, '[r:5.]  piecewise joint:  meet + slopes match;   max{f, g}: corner where they cross with different slopes', size=28, color='blue'))
beat(p, '''Derivatives: f dash positive तो increasing. f double dash negative तो max, positive तो min. MVT: f of b minus f of a, बराबर f dash of c, into b minus a. Integration: by parts, substitution, odd function zero, और a plus b minus x.''',
     T(7, '[r:6.]  f′ > 0 increasing (at EVERY point);   f′ = 0 and f″ < 0 → max,  f″ > 0 → min', size=28, color='black'),
     T(8, '[r:7.]  MVT:  f(b) − f(a) = f′(c)(b − a);   f(x) ± f(−x) keeps even / odd powers', size=28, color='black'),
     T(9, '[r:8.]  by parts ∫u dv = uv − ∫v du (ILATE);   substitution: change the limits too', size=28, color='black'),
     T(10, '[r:9.]  odd f on [−a, a] → 0;   even → 2∫₀ᵃ;   ∫ₐᵇ f(x) dx = ∫ₐᵇ f(a + b − x) dx', size=28, color='black'),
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
beat(p, '''आज का homework: आज के 20 PYQs, solutions देखे बिना फिर से solve कीजिए। कोई गलत हो, तो video का वो part दोबारा देखिए। Chapters description में हैं।''',
     Box(180, L(10) - 46, 1060, 140, None, 'red', fill='pink'),
     T(10, 'Homework: re-solve all 20 PYQs of today', x=210, size=34, font='bold', color='black'),
     T(11, 'without the solutions. Wrong? Rewatch that part.', x=210, size=31, color='black'),
     Stamp(1100, 120, 'PRACTICE', rot=-6))

p = page('Calculus Done! See You on Day 7', 5)
beat(p, '''Day 6 complete! Calculus का 2016 से 2026 तक का हर एक PYQ हमने solve कर लिया, total 20 questions, 23 marks. और यह topic भी हर एक paper में आया है।''',
     T(0, 'Day 6 done  ✓   Calculus done  ✓', size=46, font='bold', color='green'),
     T(1, 'limits · continuity · derivatives · maxima & minima · integrals · all 20 PYQs', size=30, color='blue'),
     T(2, 'every Calculus PYQ of 2016–2026 solved  (20 questions, 23 marks)', size=31, font='bold', color='black'))
beat(p, '''कल Day 7: probability और statistics. Conditional probability, Bayes theorem, random variables, और binomial, Poisson, exponential जैसे distributions. Video helpful लगा तो like कीजिए, TechVibe24 को subscribe कीजिए, bell icon दबाइए, और अपने GATE group में share कीजिए। Comment में बताइए: आज के 20 में से सबसे मुश्किल question कौन सा लगा? कल मिलते हैं।''',
     Box(180, L(4) - 46, 1540, 76, None, 'blue', fill='sky'),
     T(4, 'Day 7 (3 Jan 2027):  Probability & Statistics — Bayes, random variables, distributions', x=210, size=30, font='bold', color='black'),
     T(6, 'Like  ·  Subscribe to @TECHVIBE24  ·  Turn on the bell  ·  Share with your GATE group', size=31, color='blue'),
     T(7, 'Comment: which of the 20 PYQs was the hardest for you?', size=31, color='blue'),
     T(10, 'GATE 2027 starts 6 Feb: 34 more days of the series. Keep going!', size=38, font='bold', color='red'),
     T(14, 'Made by P Om Shiva, M.Tech CSE (2nd year), Pondicherry University  ·  Voiceover is AI-generated', size=24, color='grey'),
     Stamp(1480, 110, 'DAY 6 DONE', rot=-6))

p = page('See you on Day 7', 5, kind='outro')
beat(p, '''Day 7 में मिलते हैं।''')
