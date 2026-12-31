# ===================================================================================== PART 5: REVISION, PRACTICE, OUTRO
chapter(5, 'Part five: आपकी one-page revision sheet, और practice कैसे करनी है।')

p = page('One-Page Revision Sheet', 5)
beat(p, '''Revision sheet, इसका screenshot ले लीजिए। Determinants: row swap से sign बदलता है, det of kA बराबर k to the n det A, product rule, और invertible मतलब det non-zero. Trace AB बराबर trace BA.''',
     T(0, '[r:1.]  swap rows: −det;  one row × k: det × k;  det(kA) = kⁿ det A;  dependent rows: det 0', size=28, color='black'),
     T(1, '[r:2.]  det(AB) = det A det B;  det Aᵀ = det A;  det A⁻¹ = 1/det A;  det(A+B) ≠ det A + det B', size=28, color='black'),
     T(2, '[r:3.]  invertible ⟺ det ≠ 0 ⟺ rank n ⟺ 0 not an eigenvalue;  tr(AB) = tr(BA);  Vandermonde', size=28, color='black'))
beat(p, '''Rank: rank plus nullity बराबर columns. Ax बराबर b: ranks अलग तो कोई solution नहीं, बराबर और n तो एक, n से कम तो infinite. Orthogonal non-zero vectors independent होते हैं।''',
     T(4, '[r:4.]  rank + nullity = n (columns);  rank(AB) ≤ min;  rank(A+B) ≤ sum;  rank(AB) ≠ rank A · rank B', size=28, color='blue'),
     T(5, '[r:5.]  Ax = b:  rank A < rank[A|b] → none;  = n → one;  < n → ∞;  never exactly 2;  Ax = 0 always has 0', size=28, color='blue'),
     T(6, '[r:6.]  orthogonal non-zero vectors are independent (≤ n in Rⁿ);  bisector  u/‖u‖ + v/‖v‖', size=28, color='blue'))
beat(p, '''Eigenvalues: sum बराबर trace, product बराबर det. A to the k का lambda to the k. Rank-1 और J minus I. Symmetric में squares का sum. Repeated eigenvalue और कम eigenvectors, तो diagonalizable नहीं। और LU: L Y बराबर b, फिर U X बराबर Y.''',
     T(8, '[r:7.]  det(A − λI) = 0;  Σλ = trace;  Πλ = det;  complex λ in conjugate pairs;  triangular: diagonal', size=28, color='black'),
     T(9, '[r:8.]  Aᵏ → λᵏ;  A⁻¹ → 1/λ;  A + cI → λ + c;  2×2 with trace 0: A² = −det(A)·I', size=28, color='black'),
     T(10, '[r:9.]  uvᵀ: 0 and vᵀu;  J − I: n − 1 and −1;  symmetric: Σaᵢⱼ² = Σλ²;  diagonalizable ⟺ n indep. eigenvectors', size=28, color='black'),
     T(11, '[r:10.] LU: U = echelon form, L = multipliers;  LY = b then UX = Y;  det A = product of U’s diagonal', size=28, color='black'),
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

p = page('Linear Algebra Done! See You on Day 6', 5)
beat(p, '''Day 5 complete! Linear algebra का 2016 से 2026 तक का हर एक PYQ हमने solve कर लिया, total 33 questions, 48 marks. और याद रखिए, यह topic हर एक paper में आया है।''',
     T(0, 'Day 5 done  ✓   Linear Algebra done  ✓', size=46, font='bold', color='green'),
     T(1, 'determinants · rank & equations · eigenvalues · LU · all 33 PYQs', size=30, color='blue'),
     T(2, 'every Linear Algebra PYQ of 2016–2026 solved  (33 questions, 48 marks)', size=31, font='bold', color='black'))
beat(p, '''कल Day 6: calculus. Limits, continuity, derivatives, maxima minima और integration. Video helpful लगा तो like कीजिए, TechVibe24 को subscribe कीजिए, bell icon दबाइए, और अपने GATE group में share कीजिए। Comment में बताइए: आज के 33 में से सबसे मुश्किल question कौन सा लगा? कल मिलते हैं।''',
     Box(180, L(4) - 46, 1540, 76, None, 'blue', fill='sky'),
     T(4, 'Day 6 (2 Jan 2027):  Calculus — limits, continuity, maxima & minima, integrals', x=210, size=30, font='bold', color='black'),
     T(6, 'Like  ·  Subscribe to @TECHVIBE24  ·  Turn on the bell  ·  Share with your GATE group', size=31, color='blue'),
     T(7, 'Comment: which of the 33 PYQs was the hardest for you?', size=31, color='blue'),
     T(10, 'GATE 2027 starts 6 Feb: 35 more days of the series. Keep going!', size=38, font='bold', color='red'),
     T(14, 'Made by P Om Shiva, M.Tech CSE (2nd year), Pondicherry University  ·  Voiceover is AI-generated', size=24, color='grey'),
     Stamp(1480, 110, 'DAY 5 DONE', rot=-6))

p = page('See you on Day 6', 5, kind='outro')
beat(p, '''Day 6 में मिलते हैं।''')
