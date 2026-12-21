# ===================================================================================== TOPIC 4: CALCULUS
chapter(4, 'Topic four. Calculus. Three questions in 2025, and each one was a single standard result. Learn the results on the next page, and these become thirty-second marks.')

p = page('Calculus: The Idea in Simple Words', 4)
beat(p, '''A limit is the value a function gets close to, as x gets close to some point. The function doesn't even have to reach it. A function is continuous at a point when its graph has no break there: the left limit, the right limit and the value are all equal.''',
     *Bul(0, 'Limit: the value f(x) gets close to as x gets close to a point'),
     *Bul(1, 'Continuous at a: left limit = right limit = f(a)   (no break in the graph)'))
beat(p, '''The derivative is the rate of change: the slope of the graph at a point. Where the slope is zero, the graph has a top, a maximum, or a bottom, a minimum. The integral is the reverse of the derivative, and a definite integral from a to b gives the area under the curve.''',
     *Bul(3, 'Derivative: rate of change = slope.  Slope 0 = a top (max) or a bottom (min)'),
     *Bul(4, 'Integral: the reverse of a derivative.  From a to b = area under the curve'))
beat(p, '''And one important fact: every differentiable function is continuous, but not the other way round. Mod x is continuous at zero, but it has a sharp corner there, so it's not differentiable at zero. Examiners love this.''',
     Ln([(1100, 820), (1300, 620), (1500, 820)], 'blue', 4), Ln([(1050, 620), (1550, 620)], 'grey', 2), Ln([(1300, 560), (1300, 840)], 'grey', 2),
     T(0, 'y = |x|', x=1420, y=700, size=30, color='blue'), T(0, 'sharp corner at 0', x=1180, y=600, size=28, color='red'),
     T(7, 'Differentiable  ⟹  continuous', size=36, font='bold', color='black'),
     T(8, 'Continuous  ⇏  differentiable', size=36, font='bold', color='red'),
     T(9, 'e.g. |x| at x = 0', size=32, color='blue'), Stamp(1500, 120, 'IMP!', rot=-6))

p = page('Calculus: Results to Memorise', 4)
beat(p, '''The standard limits. Sine x over x tends to one as x tends to zero. a to the x minus one, over x, tends to log a. x to the n minus a to the n, over x minus a, tends to n a to the n minus one. And the most important one: one plus a over x, whole to the power b x, tends to e to the power a b, as x goes to infinity.''',
     T(0, 'x → 0:   sin x / x → 1        (aˣ − 1)/x → ln a        (xⁿ − aⁿ)/(x − a) → n aⁿ⁻¹  (x → a)', size=32, color='black'),
     T(1, 'x → ∞:   (1 + a/x)^(bx) → [r:e^(ab)]          1^∞ form:  lim f^g = e^(lim g(f − 1))', size=32, font='bold', color='black'))
beat(p, '''The standard derivatives: x to the n gives n x to the n minus one. Sine gives cosine, cosine gives minus sine, e to the x stays the same, and log x gives one over x. Plus the product rule, the quotient rule, and the chain rule.''',
     T(3, "(xⁿ)′ = n xⁿ⁻¹    (sin x)′ = cos x    (cos x)′ = −sin x    (eˣ)′ = eˣ    (ln x)′ = 1/x", size=32, color='blue'),
     T(4, "(uv)′ = u′v + uv′      (u/v)′ = (u′v − uv′)/v²      chain: f(g(x))′ = f′(g(x)) · g′(x)", size=32, color='blue'))
beat(p, '''And the integrals: x to the n becomes x to the n plus one over n plus one. And a very useful pattern: when the top is the derivative of the bottom, the integral of f dash over f is log of mod f, plus C. For area between two curves, integrate the top curve minus the bottom curve.''',
     T(6, '∫ xⁿ dx = xⁿ⁺¹/(n + 1) + C        ∫ eˣ dx = eˣ + C        ∫ 1/x dx = ln|x| + C', size=32, color='black'),
     Box(180, L(7) - 46, 1300, 76, None, 'green', fill='green'),
     T(7, '∫ f′(x)/f(x) dx = ln|f(x)| + C     (top = derivative of bottom)', x=210, size=34, font='bold', color='black'),
     T(9, 'Area between curves = ∫ (top − bottom) dx', size=32, color='black'))
beat(p, '''For maximum and minimum: solve f dash of x equals zero. If the second derivative is negative there, it's a maximum. If it's positive, it's a minimum. And for a zero over zero limit, L'Hôpital's rule lets you differentiate the top and the bottom separately.''',
     T(11, "Max / min: f′(x) = 0;   f″ < 0 → maximum,   f″ > 0 → minimum", size=32, color='blue'),
     T(12, "0/0 limit: L'Hôpital — differentiate top and bottom separately", size=32, color='blue'),
     Stamp(1500, 120, 'MEMORISE', rot=-6))

p = page('PYQs 2025 Q31 and Q33: Limit and Integral', 4)
beat(p, '''2025, question thirty-one. Find the limit of one plus two over three x, to the power x, as x goes to infinity. Options: e, e squared, e to the two thirds, and one over e cubed.''',
     *Q(0, '[2025 Q31]', 'Find the limit of (1 + 2/(3x))ˣ as x → ∞.', ['e', 'e²', 'e^(2/3)', '1/e³'])[0])
beat(p, '''This is exactly the form one plus a over x, to the power b x, with a equal to two thirds and b equal to one. So the limit is e to the a b, which is e to the two thirds. Option three. No calculation needed.''',
     T(4, '(1 + a/x)^(bx) → e^(ab)   with   a = 2/3,  b = 1', size=34, color='blue'),
     *Ans(5, 'Answer: (3) e^(2/3)'))
beat(p, '''Question thirty-three. Evaluate the integral of two x plus one, over x squared plus x plus two.''',
     *Q(7, '[2025 Q33]', 'Evaluate ∫ (2x + 1)/(x² + x + 2) dx.')[0])
beat(p, '''Look at the top: two x plus one is exactly the derivative of the bottom, x squared plus x plus two. Whenever that happens, the answer is log of the bottom, plus C. So it's log of mod x squared plus x plus two, plus C. Always check this pattern first, because it saves a lot of time.''',
     T(10, 'd/dx (x² + x + 2) = 2x + 1  = the top!', size=34, color='blue'),
     *Ans(11, 'Answer: ln|x² + x + 2| + C'), Stamp(1500, 120, '30 SECONDS', rot=-6))

p = page('PYQ 2025 Q32: Continuous but Not Differentiable', 4)
beat(p, '''Question thirty-two tested this idea. f of x is x sine one over x when x is not zero, and f of zero is zero. What happens at x equals zero?''',
     *Q(0, '[2025 Q32, the idea tested]', 'f(x) = x sin(1/x) for x ≠ 0, and f(0) = 0. What is true at x = 0?')[0])
beat(p, '''First, continuity. Sine of anything stays between minus one and one. So mod of x sine one over x is at most mod x, which goes to zero. So the limit is zero, which equals f of zero. f is continuous at zero.''',
     T(4, '|sin(1/x)| ≤ 1   so   |x sin(1/x)| ≤ |x| → 0 = f(0)', size=34, color='blue'),
     T(5, 'so f is [g:continuous] at 0', size=34, color='black'))
beat(p, '''Now the derivative at zero. It's the limit of f of h minus f of zero, over h, which is h sine one over h, over h: just sine one over h. As h goes to zero, sine one over h keeps swinging between minus one and one, and never settles. So the limit does not exist, and f is not differentiable at zero.''',
     T(7, "f′(0) = lim [h sin(1/h) − 0] / h = lim sin(1/h)   keeps swinging between −1 and 1", size=32, color='blue'),
     T(8, 'so f is [r:not differentiable] at 0', size=34, color='black'),
     *Ans(10, 'Answer: continuous at 0, but not differentiable'))
beat(p, '''Compare with x squared sine one over x. That one is both continuous and differentiable at zero, because the extra x makes the slope go to zero. Remember the pair: x sine one over x, continuous only. x squared sine one over x, both.''',
     T(12, 'x sin(1/x): continuous only          x² sin(1/x): continuous AND differentiable', size=32, font='bold', color='red'),
     Stamp(1500, 120, 'CLASSIC', rot=-6))

p = page('Practice: Limit, Maxima and Area', 4)
beat(p, '''Three quick practice questions. First: the limit of sine three x over x as x goes to zero. Write it as three times sine three x over three x. The second part goes to one, so the answer is three.''',
     T(0, '[Practice]  lim (x → 0) sin 3x / x', size=34, font='bold', color='green'),
     T(1, '= 3 × [sin 3x / 3x] → 3 × 1 = 3', size=34, color='blue'), *Ans(2, 'Answer: 3'))
beat(p, '''Second: find the maximum and minimum of x cubed minus three x. The derivative is three x squared minus three, which is zero at x equals plus or minus one. The second derivative, six x, is negative at minus one, so that's a maximum: f of minus one is two. It's positive at one, so that's a minimum: f of one is minus two.''',
     T(4, '[Practice]  max and min of f(x) = x³ − 3x', size=34, font='bold', color='green'),
     T(5, "f′ = 3x² − 3 = 0  so  x = ±1;   f″ = 6x:   x = −1 → max f = 2,   x = 1 → min f = −2", size=32, color='blue'),
     *Ans(6, 'Answer: max 2 at x = −1, min −2 at x = 1'))
beat(p, '''Third: the area enclosed by y equals x and y equals x squared. They meet at zero and one, and between them, the line is on top. So the area is the integral from zero to one of x minus x squared: one half minus one third, which is one sixth.''',
     T(8, '[Practice]  area between y = x and y = x²', size=34, font='bold', color='green'),
     T(9, 'meet at x = 0, 1;  line on top:  ∫₀¹ (x − x²) dx = 1/2 − 1/3 = 1/6', size=32, color='blue'),
     *Ans(10, 'Answer: 1/6'),
     Ln([(1400, 940), (1700, 640)], 'blue', 3), Ln([(1400 + 30 * k, 940 - 300 * (k / 10) ** 2) for k in range(11)], 'red', 3),
     Ln([(1380, 940), (1740, 940)], 'grey', 2), Ln([(1400, 960), (1400, 620)], 'grey', 2),
     T(0, 'y = x', x=1480, y=720, size=26, color='blue'), T(0, 'y = x²', x=1620, y=880, size=26, color='red'))
