# ===================================================================================== PART 6: REVISION, PRACTICE, OUTRO
chapter(6, 'Part six: आपकी one-page revision sheet, और practice कैसे करनी है।')

p = page('One-Page Revision Sheet', 6)
beat(p, '''Revision sheet, इसका screenshot ले लीजिए। Basics: K n की edges, handshake lemma, odd degree vertices even, और disconnected graph में maximum edges. Trees: n minus 1 edges, Cayley, और cycle पर swap.''',
     T(0, '[r:1.]  Kₙ: n(n−1)/2 edges;  Kₘ,ₙ: mn;  Σdeg = 2|E|;  #odd-degree vertices is even;  δn ≤ 2|E|', size=28, color='black'),
     T(1, '[r:2.]  disconnected: at most (n−1)(n−2)/2 edges;  k components: C(n−k+1, 2);  connected: ≥ n−1', size=28, color='black'),
     T(2, '[r:3.]  tree: n−1 edges, one path;  Cayley nⁿ⁻²;  e, f on a cycle can be swapped;  Kₙ (n≥4): 2 disjoint trees', size=28, color='black'))
beat(p, '''Colouring: clique से lower bound, colouring बनाकर upper bound. Bipartite मतलब 2 colours मतलब कोई odd cycle नहीं, BFS से V plus E. Greedy, Delta plus 1. Edge colouring, Delta या Delta plus 1.''',
     T(4, '[r:4.]  χ: clique gives ≥,  a real colouring gives ≤;  even cycle 2, odd 3, tree 2, planar ≤ 4', size=28, color='blue'),
     T(5, '[r:5.]  bipartite ⟺ 2-colourable ⟺ no odd cycle;  BFS Θ(V+E);  greedy: proper, ≤ Δ+1, not always χ', size=28, color='blue'),
     T(6, '[r:6.]  χ = k ⇒ independent set ≥ n/k and ≥ k(k−1)/2 edges;  edge colouring Δ or Δ+1 (bipartite: Δ)', size=28, color='blue'))
beat(p, '''Planar: V minus E plus F बराबर 2. Hamiltonian cycles, n minus 1 factorial by 2. Cover से बाहर वाले vertex के सारे neighbours अंदर. Petersen के facts. और matrix: A to the k, walks गिनता है, और triangles, trace of A cube by 6.''',
     T(8, '[r:7.]  V − E + F = 2;  E ≤ 3V − 6;  K₅, K₃,₃ not planar;  Hamiltonian cycles in Kₙ: (n−1)!/2', size=28, color='black'),
     T(9, '[r:8.]  v ∉ cover ⇒ all its neighbours in;  Petersen: 10 v, 15 e, degree 3, girth 5, χ 3, max IS 4', size=28, color='black'),
     T(10, '[r:9.]  (Aᵏ)ᵢⱼ = walks of length k;  diag(A²) = degrees;  triangles = trace(A³)/6;  A² = I ⇒ perfect matching', size=28, color='black'),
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
beat(p, '''आज का homework: आज के 24 PYQs, solutions देखे बिना फिर से solve कीजिए। कोई गलत हो, तो video का वो part दोबारा देखिए। Chapters description में हैं।''',
     Box(180, L(10) - 46, 1060, 140, None, 'red', fill='pink'),
     T(10, 'Homework: re-solve all 24 PYQs of today', x=210, size=34, font='bold', color='black'),
     T(11, 'without the solutions. Wrong? Rewatch that part.', x=210, size=31, color='black'),
     Stamp(1100, 120, 'PRACTICE', rot=-6))

p = page('Discrete Maths Done! See You on Day 5', 6)
beat(p, '''Day 4 complete, और इसके साथ discrete maths पूरा! चार दिनों में हमने 2016 से 2026 तक का discrete maths का हर एक PYQ solve कर लिया, total 83 questions.''',
     T(0, 'Day 4 done  ✓   Discrete Maths done  ✓', size=46, font='bold', color='green'),
     T(1, 'basics · trees · colouring · planar & covers · adjacency matrix · all 24 PYQs', size=30, color='blue'),
     T(2, 'Days 1–4:  every Discrete Maths PYQ of 2016–2026 solved  (83 questions)', size=31, font='bold', color='black'))
beat(p, '''कल नए साल का पहला दिन, और Day 5: linear algebra. Video helpful लगा तो like कीजिए, TechVibe24 को subscribe कीजिए, bell icon दबाइए, और अपने GATE group में share कीजिए। Comment में बताइए: आज के 24 में से सबसे मुश्किल question कौन सा लगा? Happy New Year, कल मिलते हैं।''',
     Box(180, L(4) - 46, 1540, 76, None, 'blue', fill='sky'),
     T(4, 'Day 5 (1 Jan 2027):  Linear Algebra        Happy New Year!', x=210, size=31, font='bold', color='black'),
     T(6, 'Like  ·  Subscribe to @TECHVIBE24  ·  Turn on the bell  ·  Share with your GATE group', size=31, color='blue'),
     T(7, 'Comment: which of the 24 PYQs was the hardest for you?', size=31, color='blue'),
     T(10, 'GATE 2027 starts 6 Feb: 36 more days of the series. Keep going!', size=38, font='bold', color='red'),
     T(14, 'Made by P Om Shiva, M.Tech CSE (2nd year), Pondicherry University  ·  Voiceover is AI-generated', size=24, color='grey'),
     Stamp(1480, 110, 'DAY 4 DONE', rot=-6))

p = page('See you on Day 5', 6, kind='outro')
beat(p, '''Day 5 में मिलते हैं।''')
