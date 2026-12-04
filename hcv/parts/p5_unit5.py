# ===================================================================================== CH 23: EMPIRICAL RESEARCH
p = chapter(23, 'Unit five. Chapter twenty-three. Empirical research methods in H C I.')

p = page('Empirical Research: Motivation', 23)
beat(p, '''Empirical means based on observation and measurement, not on opinion. Empirical research in H C I answers questions with evidence: we test real people, collect data, and analyse it. For example: is a new keyboard layout really faster than the old one? Opinions differ; an experiment decides.''',
     T(0, '[h:Empirical]: based on observation and measurement, not opinion', size=34, color='black'),
     T(1, 'e.g. "Is the new keyboard layout faster?"  ->  test people, measure, analyse', size=32))
beat(p, '''Why do we need it? Experts' guidelines and models can be wrong for a new situation. Designers are not typical users. And managers trust numbers. Empirical research gives reliable evidence to choose between designs, to find out why users behave as they do, and to build new theories.''',
     *Bul(3, 'guidelines and models can be [r:wrong] in new situations', size=32), *Bul(4, 'designers are [r:not] typical users', size=32),
     *Bul(5, 'evidence to choose between designs, explain behaviour, build theories', size=32))
beat(p, '''There are three main kinds of research: observational methods, like interviews and field studies, which describe what happens. Correlational studies, which find relationships, like: users who are older type slower. And experiments, which find causes: changing the layout causes faster typing. Only a controlled experiment can show cause and effect.''',
     Tab(180, L(7), [380, 560, 600], 58, [['Method', 'Shows', 'Example'], ['Observational', 'what happens', 'field study, interview'],
                                         ['Correlational', 'a relationship', 'older users type slower'], ['Experimental', '[h:cause and effect]', 'layout B causes faster typing']],
         color='blue', size=30, fills={(3, 0): 'yellow'}))

p = page('Empirical Research: Issues', 23)
beat(p, '''Doing good research in H C I raises several issues. Ethics: participants must give informed consent, can leave at any time, and their data must be kept private. Experiments on people need approval from an ethics committee.''',
     *Bul(0, '[h:Ethics]: informed consent, freedom to leave, privacy; ethics committee approval', size=31))
beat(p, '''Sampling: participants should represent the real users. Testing only computer science students when the users are elderly shopkeepers gives wrong answers. Validity: internal validity means the result is really caused by what we changed, not by something else. External validity means the result generalises to the real world. Lab experiments have high internal validity, but may have low external, or ecological, validity.''',
     *Bul(2, '[h:Sampling]: participants must represent the real users', size=31),
     *Bul(3, '[h:Internal validity]: the effect is really caused by what we changed', size=31),
     *Bul(4, '[h:External (ecological) validity]: the result holds in the real world', size=31),
     T(5, 'Lab: high internal, lower external validity.   Field: the opposite.', x=254, size=29, color='green'))
beat(p, '''Other issues: the number of participants, which affects the statistical power; the time and cost of experiments; learning and fatigue effects when people do many conditions; and the Hawthorne effect, where people behave differently simply because they know they're being watched.''',
     *Bul(7, 'sample size and statistical power;  time and cost', size=31), *Bul(8, 'learning and fatigue effects', size=31),
     *Bul(9, '[h:Hawthorne effect]: people change behaviour when they know they are observed', size=31),
     Stamp(1500, L(11), '5 MARKS', rot=-6))

# ===================================================================================== CH 24: RESEARCH QUESTIONS
p = chapter(24, 'Chapter twenty-four. Research question formulation.')

p = page('Formulating a Research Question', 24)
beat(p, '''Everything starts with a good research question. A weak question is vague: is the new keyboard good? A strong question is specific and testable: does keyboard layout, A, B or C, affect typing speed in words per minute, for adult smartphone users?
A good research question is clear, focused, testable with data, and useful to answer.''',
     T(0, 'Weak (vague): "Is the new keyboard good?"', size=33, color='red'),
     T(1, 'Strong (testable): "Does keyboard [h:layout] (A, B, C) affect [h:typing speed] (wpm) of adult smartphone users?"', size=29, color='green'),
     T(3, 'Good question: [h:clear, focused, testable, useful]', size=34, color='black'))
beat(p, '''Techniques to formulate questions. Start from a real problem you observed, or a gap in published research. Narrow it down from a broad topic to one specific question. Name exactly what you'll change and what you'll measure. And check it's feasible with your time, participants and equipment.
MacKenzie suggests a simple test: can you write the question as: does X affect Y? If yes, it's testable.''',
     *Bul(5, 'start from an observed problem, or a gap in the literature', size=31), *Bul(6, 'narrow: broad topic -> one specific question', size=31),
     *Bul(7, 'name what you [h:change] and what you [h:measure]', size=31), *Bul(8, 'check feasibility: time, participants, equipment', size=31),
     T(10, 'Test: can it be written as [h:"Does X affect Y?"]  ->  then it is testable', size=33, color='black'))

p = page('Hypotheses and Variables', 24)
beat(p, '''From the question, we write two hypotheses. The null hypothesis, H zero, says there's no effect: the mean typing speeds of layouts A, B and C are equal. The alternative hypothesis, H one, says there is an effect: at least one mean is different. Statistics never proves H one directly; it tells us whether we can reject H zero.''',
     T(0, '[h:H₀] (null): no effect:  μA = μB = μC', size=36, color='black'), T(1, '[h:H₁] (alternative): at least one mean is different', size=36, color='black'),
     T(2, 'We test whether we can [h:reject H₀]', size=32, color='green'))
beat(p, '''Now the variables. The independent variable is what we change: the keyboard layout, with three levels, A, B and C. The dependent variable is what we measure: typing speed in words per minute, and maybe the error rate. Control variables are kept the same for everyone: same phone, same text, same room. Random variables are allowed to vary randomly, like the participants' age, so they average out. And a confounding variable is one that changes along with the independent variable, and spoils the result. For example, if everyone tries layout A first, they'll be more practised on B and C.''',
     Tab(180, L(4), [380, 560, 620], 58, [['Variable', 'Meaning', 'In our example'], ['Independent', 'what we change', 'keyboard layout: A, B, C (3 levels)'],
                                         ['Dependent', 'what we measure', 'typing speed (wpm), error rate'], ['Control', 'kept the same for all', 'same phone, text, room'],
                                         ['Random', 'allowed to vary randomly', 'age, experience (they average out)'],
                                         ['Confounding', 'varies along with the IV: spoils results', 'everyone tries A first (practice)']], color='blue', size=29,
         fills={(1, 0): 'yellow', (2, 0): 'yellow', (5, 0): 'pink'}),
     Stamp(1500, L(13), 'MOST ASKED', rot=-6))

# ===================================================================================== CH 25: EXPERIMENT DESIGN
p = chapter(25)

p = page('Within-Subjects vs Between-Subjects', 25)
beat(p, '''Experiment design decides who does which condition. In a between-subjects design, each participant does only one condition: group one uses layout A, group two uses B, group three uses C. There are no learning effects between conditions, but we need more participants, and differences between people add noise.''',
     T(0, '[h:Between-subjects]: each person does [h:one] condition (different groups)', size=33, color='black'))
beat(p, '''In a within-subjects, or repeated measures, design, every participant does all the conditions. We need fewer people, and each person is compared with themselves, which removes the noise of individual differences. But order effects appear: learning, fatigue and boredom. We fix that by counterbalancing.''',
     T(2, '[h:Within-subjects] (repeated measures): each person does [h:all] conditions', size=33, color='black'),
     Tab(180, L(4), [400, 560, 560], 60, [['', 'Between-subjects', 'Within-subjects'], ['Each person does', 'one condition', 'all conditions'],
                                         ['Participants needed', 'more', 'fewer'], ['Individual differences', 'add noise', 'removed (own baseline)'],
                                         ['Order effects', 'none', 'yes: learning, fatigue -> counterbalance']], color='blue', size=30))

p = page('Counterbalancing: Latin Squares', 25)
L3 = latin(3); B4 = balanced_latin(4); AB = 'ABCD'
beat(p, '''Counterbalancing means changing the order of conditions across participants, so that order effects cancel out. With three conditions, there are six possible orders. A Latin square uses fewer: each condition appears exactly once in each position. For three layouts: A B C, then B C A, then C A B.''',
     T(0, '[h:Counterbalancing]: vary the order of conditions so order effects cancel', size=33, color='black'),
     Tab(220, L(2), [180] + [110] * 3, 58, [['Group', '1st', '2nd', '3rd']] + [[f'G{i + 1}'] + [AB[v] for v in row] for i, row in enumerate(L3)], color='blue', size=32),
     T(0, '3 × 3 Latin square:', x=220, y=L(2) - 20, size=28, color='red'),
     T(0, 'each condition once in', x=820, y=L(3), size=30), T(0, 'every position', x=820, y=L(4), size=30))
beat(p, '''But in a simple Latin square, A is always followed by B. If doing A helps B, that effect isn't balanced. A balanced Latin square fixes this: every condition comes before and after every other condition the same number of times. For four conditions, the rows are A B D C, B C A D, C D B A, and D A C B. For an even number of conditions, the first row follows the pattern one, two, n, three, n minus one, and so on, and each next row adds one.''',
     Tab(1180, L(2), [180] + [100] * 4, 58, [['Group', '1st', '2nd', '3rd', '4th']] + [[f'G{i + 1}'] + [AB[v] for v in row] for i, row in enumerate(B4)], color='green', size=32),
     T(0, 'Balanced 4 × 4:', x=1180, y=L(2) - 20, size=28, color='red'),
     T(9, 'Balanced: each condition [h:precedes and follows] every other one equally often', size=32, color='black'),
     T(10, 'first row: 1, 2, n, 3, n - 1, ...;  each next row: add 1 (mod n)', size=31))
beat(p, '''So for our keyboard study with three layouts, a within-subjects design with fifteen people would use the three orders, five people each. In our ANOVA example, to keep the maths simple, we'll use a between-subjects design: three groups of five.''',
     T(12, 'Our ANOVA example: between-subjects, [h:3 groups × 5 people] = 15 participants', size=32, color='green'),
     Stamp(1500, L(13), '10 MARKS', rot=-6))

# ===================================================================================== CH 26: DATA ANALYSIS BASICS
p = chapter(26)

p = page('Describing the Data', 26)
mA, sA = mean_sd(ANOVA_G['Layout A'])
beat(p, '''Here's the data from our keyboard experiment: typing speeds in words per minute. Layout A: forty, forty-two, thirty-eight, forty-one, thirty-nine. Layout B: forty-five, forty-seven, forty-four, forty-six, forty-eight. Layout C: forty-two, forty-four, forty-one, forty-three, forty-five.''',
     Tab(180, 236, [220] + [100] * 5 + [140, 140], 58, [['Layout', 'P1', 'P2', 'P3', 'P4', 'P5', 'mean', 'SD']] +
         [[k.split()[1]] + list(v) + [f'{mean_sd(v)[0]:g}', f'{mean_sd(v)[1]:.2f}'] for k, v in ANOVA_G.items()], color='blue', size=31,
         fills={(r, 6): 'yellow' for r in (1, 2, 3)}))
beat(p, '''First we describe the data. The mean is the average. For A: forty plus forty-two plus thirty-eight plus forty-one plus thirty-nine is two hundred, over five: forty. B's mean is forty-six, and C's is forty-three.
The standard deviation, S D, measures the spread. For A, the deviations from forty are zero, two, minus two, one, minus one. Their squares add up to ten. Divide by n minus one, four: two point five. The square root is one point five eight.''',
     T(6, 'Mean A = (40 + 42 + 38 + 41 + 39) / 5 = 200 / 5 = [h:40]', size=32, color='black'),
     T(7, f'SD A: deviations 0, 2, -2, 1, -1;  squares 0 + 4 + 4 + 1 + 1 = 10;  10 / (5 - 1) = 2.5;  √2.5 = [h:{sA:.2f}]', size=30, color='black'),
     T(8, 'SD = √( Σ(x - mean)² / (n - 1) )', size=32, color='red'))
beat(p, '''Layout B has the highest mean. But is the difference real, or just luck in who we tested? That's what hypothesis testing answers.''',
     T(10, 'B looks fastest. Real difference, or just [r:chance]?  ->  hypothesis testing', size=33, color='green'))

p = page('Hypothesis Testing and p-Values', 26)
beat(p, '''Hypothesis testing works like a court case. H zero, no effect, is assumed true, like innocent until proven guilty. We compute a test statistic from the data, and its p-value: the probability of getting a result at least this extreme if H zero were true. If the p-value is smaller than the significance level alpha, usually zero point zero five, we reject H zero, and say the result is statistically significant.''',
     T(0, 'Assume [h:H₀ true] ("innocent until proven guilty")', size=33, color='black'),
     T(1, '[h:p-value] = probability of a result this extreme [h:if H₀ were true]', size=33, color='black'),
     T(2, 'p < α (usually 0.05)  ->  [h:reject H₀]: the effect is statistically significant', size=33, color='black'))
beat(p, '''Two kinds of mistakes are possible. A type one error is rejecting H zero when it's actually true: a false alarm. Its probability is alpha. A type two error is failing to reject H zero when there really is an effect: a miss. More participants reduce type two errors.''',
     Tab(180, L(4), [420, 560, 560], 58, [['', 'H₀ actually true', 'H₀ actually false'], ['Reject H₀', 'Type I error (false alarm, α)', 'correct'],
                                         ['Do not reject H₀', 'correct', 'Type II error (miss, β)']], color='blue', size=30,
         fills={(1, 1): 'pink', (2, 2): 'pink'}))
beat(p, '''Which test? To compare two conditions, we use a t-test. To compare three or more conditions, we use analysis of variance, ANOVA. Why not just do many t-tests? Because each test has a five percent chance of a false alarm, and with three tests the chance of at least one grows to about fourteen percent. ANOVA tests all the groups at once, at five percent.''',
     T(9, '2 conditions: [h:t-test].   3 or more: [h:ANOVA]', size=34, color='black'),
     T(10, 'Why not 3 t-tests? 1 - 0.95³ = 0.14  ->  14% chance of a false alarm (not 5%)', size=32, color='red'))

# ===================================================================================== CH 27: ONE-WAY ANOVA
p = chapter(27, 'Chapter twenty-seven. One-way ANOVA, with a full numerical.')
A = anova1(list(ANOVA_G.values())); G = list(ANOVA_G.values())

p = page('One-Way ANOVA: The Idea', 27)
beat(p, '''One-way ANOVA, analysis of variance, tests whether the means of three or more groups are equal. One-way means there's one independent variable, here the layout.
The idea: split the total variation in the data into two parts. Variation between the groups, caused by the different layouts. And variation within the groups, caused by differences between people, which is just noise. If the between-group variation is much bigger than the within-group noise, the layouts really differ.''',
     T(0, 'One-way ANOVA: are the means of [h:3 or more groups] equal? (one independent variable)', size=32, color='black'),
     T(1, '[h:SS total = SS between + SS within]', x=220, size=38, color='black'),
     T(2, 'between: caused by the layouts (signal)     within: differences between people (noise)', x=220, size=30))
beat(p, '''The test statistic is F: the mean square between, divided by the mean square within. A mean square is a sum of squares divided by its degrees of freedom. If H zero is true, F is close to one. A large F means a real difference.''',
     Box(180, L(4) - 10, 1500, 230, None, 'red', fill='pink'),
     T(4, 'SSB = Σ nⱼ (meanⱼ - grand mean)²        dfB = k - 1', x=210, y=L(4) + 30, size=33, color='black'),
     T(5, 'SSW = Σ Σ (x - meanⱼ)²                    dfW = N - k', x=210, y=L(5) + 30, size=33, color='black'),
     T(6, '[k:F = MSB / MSW],   MSB = SSB / dfB,   MSW = SSW / dfW', x=210, y=L(6) + 30, size=33, font='bold', color='black'),
     T(9, 'k = number of groups,  N = total participants,  nⱼ = people in group j', size=30, color='blue'),
     Stamp(1500, L(11), 'LEARN FORMULAS', rot=-6))

p = page('One-Way ANOVA: Numerical', 27)
beat(p, f'''Now the full numerical. k is three groups, N is fifteen people, and n is five per group. The group means are forty, forty-six and forty-three. The grand mean, the mean of all fifteen values, is forty-three.
Step one, sum of squares between. Five times forty minus forty-three squared, which is nine, plus five times forty-six minus forty-three squared, nine, plus five times zero. That's five times eighteen: ninety.''',
     T(0, 'k = 3,  N = 15,  n = 5;  means 40, 46, 43;  grand mean = 645 / 15 = [h:43]', size=32, color='black'),
     T(1, 'Step 1:  SSB = 5(40 - 43)² + 5(46 - 43)² + 5(43 - 43)² = 5(9 + 9 + 0) = [h:90]', size=32, color='black'))
beat(p, f'''Step two, sum of squares within. Inside each group, add the squared deviations from that group's mean. For A, we already found ten. B: deviations minus one, one, minus two, zero, two: also ten. C: also ten. So SSW is thirty. Check: the total sum of squares is one hundred and twenty, which is ninety plus thirty.''',
     T(3, 'Step 2:  SSW = 10 (A) + 10 (B) + 10 (C) = [h:30]      check: SST = 120 = 90 + 30', size=32, color='black'))
beat(p, f'''Step three, degrees of freedom: between is k minus one, two. Within is N minus k, twelve. Step four, mean squares: MSB is ninety over two, forty-five. MSW is thirty over twelve, two point five. Step five: F is forty-five over two point five, which is eighteen.''',
     T(5, 'Step 3:  dfB = k - 1 = 2,   dfW = N - k = 12', size=32, color='black'),
     T(6, 'Step 4:  MSB = 90 / 2 = 45,   MSW = 30 / 12 = 2.5', size=32, color='black'),
     T(7, f'Step 5:  F = 45 / 2.5 = [h:{A["F"]:g}]', size=34, color='black'))
beat(p, f'''Here's the ANOVA table, the standard way to show the result. Step six: compare with the critical value from the F table, for two and twelve degrees of freedom at alpha zero point zero five: three point eight nine. Eighteen is far bigger than three point eight nine, so we reject H zero. The p-value is about zero point zero zero zero two, much less than zero point zero five.''',
     Tab(180, L(9), [240, 160, 120, 160, 160, 300], 54, [['Source', 'SS', 'df', 'MS', 'F', 'p'],
                                                         ['Between', f'{A["ssb"]:g}', A['dfb'], f'{A["msb"]:g}', f'{A["F"]:g}', f'{A["p"]:.4f}'],
                                                         ['Within', f'{A["ssw"]:g}', A['dfw'], f'{A["msw"]:g}', '', ''], ['Total', f'{A["sst"]:g}', A['dfb'] + A['dfw'], '', '', '']],
         color='blue', size=30, fills={(1, 4): 'yellow'}),
     T(0, f'Step 6:  F crit (2, 12; 0.05) = {A["Fcrit"]:.2f}', x=1380, y=L(9) + 20, size=28, color='red'),
     T(0, f'F = 18 > {A["Fcrit"]:.2f}', x=1380, y=L(10) + 20, size=30, color='black'),
     T(0, '-> [h:reject H₀]', x=1380, y=L(11) + 20, size=32, color='black'))

p = page('ANOVA: Reporting and Post-Hoc Tests', 27)
q, hsd = tukey_hsd(G, A['msw'], A['dfw'])
beat(p, '''In a research paper, we report it in one line: the effect of keyboard layout on typing speed was statistically significant, F of two comma twelve equals eighteen point zero, p less than zero point zero zero one. In words: the layouts really differ.''',
     Box(180, L(0) - 10, 1500, 90, None, 'green', fill='green'),
     T(0, '"The effect of layout on typing speed was significant, [k:F(2, 12) = 18.0, p < .001]"', x=210, y=L(0) + 30, size=33, color='black'))
beat(p, f'''But ANOVA only tells us that at least one mean differs, not which ones. For that, we use a post-hoc test, like Tukey's H S D, honestly significant difference. Here, the H S D is about two point six seven words per minute. Two means that differ by more than that are significantly different. B minus A is six, C minus A is three, and B minus C is three: all three are bigger than two point six seven. So B is fastest, then C, then A.''',
     T(3, f"Post-hoc: [h:Tukey's HSD] = q × √(MSW / n) = {q:.2f} × √(2.5 / 5) = [h:{hsd:.2f}] wpm", size=31, color='black'),
     T(4, 'B - A = 6,  C - A = 3,  B - C = 3:  all > 2.67  ->  [h:B > C > A]', x=220, size=32, color='black'))
beat(p, '''ANOVA assumes three things: the data in each group is roughly normally distributed, the groups have similar variances, and the observations are independent. A within-subjects design uses repeated measures ANOVA instead, and two independent variables need a two-way ANOVA.''',
     T(7, 'Assumptions: [h:normal] data, [h:equal variances], [h:independent] observations', size=32, color='black'),
     T(8, 'within-subjects -> repeated-measures ANOVA;   two IVs -> two-way ANOVA', size=31, color='blue'),
     Stamp(1500, L(11), 'NUMERICAL', rot=-6))
