# ===================================================================================== CH 7: DDA
p = chapter(7, 'Unit two. Chapter seven. The D D A line drawing algorithm.')

p = page('Drawing a Line with Pixels', 7)
beat(p, '''A line on paper is perfectly smooth. But a screen has only whole-number pixels. So to draw a line, we must decide which pixels are closest to the true line. This is called scan conversion, or rasterisation.''',
     T(0, '[h:Scan conversion]: choosing the pixels closest to the true line (or circle)', size=35, color='black'))
beat(p, '''The line from x one, y one, to x two, y two has slope m equal to delta y over delta x, the change in y divided by the change in x. Its equation is y equals m x plus c.
If the slope is between minus one and one, the line is flatter, so we step along x, one pixel at a time. If it's steeper, we step along y.''',
     T(2, 'm = Δy / Δx = (y₂ - y₁) / (x₂ - x₁)        y = m·x + c', size=38, color='black'),
     T(3, '|m| ≤ 1: step in [h:x] (flat line)      |m| > 1: step in [h:y] (steep line)', size=34))
beat(p, '''A good line algorithm should give a straight-looking line, with even brightness, that starts and ends exactly at the end points, and it must be fast, because lines are drawn millions of times.''',
     T(5, 'Good line: looks straight · even brightness · exact end points · [h:fast]', size=34, color='green'))

p = page('The DDA Algorithm', 7)
beat(p, '''D D A stands for digital differential analyser. Find delta x and delta y. The number of steps is the bigger of the absolute values of delta x and delta y. Then the x increment is delta x over steps, and the y increment is delta y over steps.
Start at the first point. At each step, add the increments, and plot the rounded values.''',
     Card(L(0) - 10, ['Algorithm DDA(x1, y1, x2, y2)', '{ dx := x2 - x1;  dy := y2 - y1;', '  steps := max(abs(dx), abs(dy));',
                      '  xinc := dx / steps;  yinc := dy / steps;', '  x := x1;  y := y1;  plot(round(x), round(y));',
                      '  for k := 1 to steps do', '  { x := x + xinc;  y := y + yinc;  plot(round(x), round(y)); } }'], w=1150, label='PSEUDOCODE'))
beat(p, '''So for a flat line, one increment is exactly one, and the other is the slope. For a steep line, y increases by one each step, and x increases by one over m.''',
     T(9, '|m| ≤ 1:  xinc = 1,  yinc = m          |m| > 1:  yinc = 1,  xinc = 1/m', size=36, color='black'))

p = page('DDA: Worked Example', 7)
xi, yi, dd = dda(*DDA_L)
g, cx, cy = PixGrid(1120, 280, 66, (2, 9), (3, 8), pix=[(rx, ry) for _, _, _, rx, ry in dd], line=DDA_L)
beat(p, '''Example: draw the line from two, three to nine, eight. Delta x is seven, delta y is five. Steps is seven. So the x increment is one, and the y increment is five over seven, zero point seven one four.''',
     T(0, 'Line (2, 3) to (9, 8):  Δx = 7,  Δy = 5,  steps = 7', size=34, color='black'),
     T(1, 'xinc = 7/7 = 1,   yinc = 5/7 = 0.714', size=34, color='red'))
beat(p, '''Start at two, three. Add the increments: three, three point seven one four, which rounds to three, four. Then four, four point four two nine: rounds to four, four. Then five, five point one four three: five, five.
Continue: six, six. Seven, seven. Eight, seven point two eight six, which rounds to seven. And finally nine, eight, the end point.''',
     Tab(180, L(3) - 10, [90, 190, 210, 230], 52, [['k', 'x', 'y', 'plot']] + [[k, f'{x:g}', f'{y:.3f}', f'({rx}, {ry})'] for k, x, y, rx, ry in dd],
         color='blue', size=29, colors={(r + 1, 3): 'green' for r in range(len(dd))}),
     *g)
beat(p, '''DDA is simple, and it avoids the multiplication of the line equation. But it uses floating point additions and rounding, which are slow, and for long lines the small round-off errors add up, so the pixels can drift away from the true line.''',
     T(13, '[g:+] simple, no multiplication per step    [r:-] floating point + rounding (slow), round-off error builds up', size=29, color='black'))

# ===================================================================================== CH 8: BRESENHAM
p = chapter(8)

p = page("Bresenham's Idea", 8)
beat(p, '''Bresenham's algorithm draws lines using only integer additions. That makes it much faster than D D A. Let's see the case where the slope is between zero and one. At every step, x increases by one, and y either stays the same or goes up by one.''',
     T(0, 'Only [h:integer] additions  ->  faster than DDA.  Case 0 < m < 1: x always +1; y stays or +1', size=32, color='black'))
beat(p, '''At column x k plus one, the true line is at height y. The lower pixel is at y k, a distance d one below the line. The upper pixel is at y k plus one, a distance d two above. If d one minus d two is negative, the lower pixel is closer.
Multiply by delta x to remove the fraction, and we get the decision parameter p k.''',
     T(2, 'd₁ = y - yₖ (to the lower pixel),   d₂ = (yₖ + 1) - y (to the upper pixel)', size=33),
     T(3, '[h:pₖ = Δx (d₁ - d₂) = 2Δy·xₖ - 2Δx·yₖ + c]   (only integers)', size=34, color='black'))
beat(p, '''The rules. Start with p zero equals two delta y minus delta x. If p k is negative, plot the lower pixel, x k plus one, y k, and add two delta y to p. Otherwise, plot the upper pixel, x k plus one, y k plus one, and add two delta y minus two delta x.''',
     Box(180, L(5) - 10, 1500, 220, None, 'red', fill='pink'),
     T(5, 'p₀ = 2Δy - Δx', x=220, y=L(5) + 30, size=36, font='bold', color='black'),
     T(6, 'if pₖ < 0:  plot (xₖ + 1, yₖ),        pₖ₊₁ = pₖ + 2Δy', x=220, y=L(6) + 30, size=34, color='black'),
     T(7, 'else:       plot (xₖ + 1, yₖ + 1),    pₖ₊₁ = pₖ + 2Δy - 2Δx', x=220, y=L(7) + 30, size=34, color='black'),
     Stamp(1500, L(10), 'LEARN THIS', rot=-6))

p = page("Bresenham: Worked Example", 8)
a2, b2, br = bresenham(*BRES_L)
g, cx, cy = PixGrid(1100, 270, 52, (20, 30), (10, 18), pix=[(x, y) for _, x, y in br], line=BRES_L)
beat(p, f'''Example: the line from twenty, ten to thirty, eighteen. Delta x is ten, delta y is eight. The slope is zero point eight. So p zero is two times eight minus ten, which is six. Two delta y is sixteen, and two delta y minus two delta x is minus four.''',
     T(0, '(20, 10) to (30, 18):  Δx = 10,  Δy = 8', size=34, color='black'),
     T(1, f'p₀ = 2·8 - 10 = 6,   2Δy = {a2},   2Δy - 2Δx = {b2}', size=34, color='red'))
beat(p, f'''p zero is six, not negative, so go up: plot twenty-one, eleven, and p becomes six minus four, two. Two is not negative: plot twenty-two, twelve, and p becomes minus two. Minus two is negative: stay level, plot twenty-three, twelve, and p becomes minus two plus sixteen, fourteen.
Continue the same way to the end point, thirty, eighteen.''',
     Tab(180, L(3) - 10, [90, 130, 260], 52, [['k', 'pₖ', 'plot']] + [[k, pk, f'({x}, {y})'] for k, (pk, x, y) in enumerate(br[1:])],
         color='blue', size=29, colors={(k + 1, 1): ('red' if pk < 0 else 'blue') for k, (pk, x, y) in enumerate(br[1:])}),
     *g)
beat(p, '''Look at the decision column: when p k is negative, shown in red, the line stays level; otherwise it steps up. Every step used only one integer addition.''',
     T(14, 'pₖ < 0 -> same y   ·   pₖ ≥ 0 -> y + 1   ·   one integer addition per pixel', size=32, color='green'))

p = page('DDA vs Bresenham', 8)
beat(p, '''Compare the two. D D A uses floating point and rounding. Bresenham uses only integer addition and subtraction. Bresenham is faster and more accurate, and it's the one used in practice. For slopes greater than one, swap the roles of x and y. For negative slopes, step y down instead of up.''',
     Tab(180, 236, [380, 560, 600], 62, [['', 'DDA', 'Bresenham'], ['Arithmetic', 'floating point', 'integer only'], ['Operations', 'addition + rounding', 'addition / subtraction'],
                                         ['Speed', 'slower', 'faster'], ['Accuracy', 'round-off errors build up', 'exact, no drift'], ['Used in', 'simple systems', 'real graphics hardware']],
         color='blue', size=31),
     T(9, '|m| > 1: swap the roles of x and y   ·   m < 0: step y down instead of up', size=32, color='black'),
     Stamp(1500, L(11), 'MOST ASKED', rot=-6))

# ===================================================================================== CH 9: MIDPOINT CIRCLE
p = chapter(9)

p = page('Circle: 8-Way Symmetry', 9)
f9 = mapper(1300, 620, 26)
beat(p, '''A circle with centre at the origin and radius r is x squared plus y squared equals r squared. A circle is symmetric: if x, y is on the circle, so are seven other points: plus or minus x, plus or minus y, and plus or minus y, plus or minus x.
So we only compute one eighth of the circle, one octant, from x equals zero to x equals y, and copy it to the other seven.''',
     T(0, 'x² + y² = r²', size=40, color='black'),
     T(1, '(x, y) gives 8 points: (±x, ±y) and (±y, ±x)', size=34, color='black'),
     T(2, 'compute only one [h:octant] (x = 0 to x = y), copy the rest', size=34),
     Ell(1300 - 260, 620 - 260, 520, 520, None, 'blue'), *Axes(f9, (-12, 12), (-12, 12), ticks=False),
     Ln([f9(-11, -11), f9(11, 11)], 'grey', 2), Ln([f9(-11, 11), f9(11, -11)], 'grey', 2),
     *[Ell(f9(a, b)[0] - 9, f9(a, b)[1] - 9, 18, 18, None, 'red', fill='pink') for a, b in [(4, 9.17), (-4, 9.17), (4, -9.17), (-4, -9.17), (9.17, 4), (-9.17, 4), (9.17, -4), (-9.17, -4)]],
     T(0, '(x, y)', x=f9(4, 9.17)[0] + 22, y=f9(4, 9.17)[1] - 22, size=26, color='red'), T(0, '(y, x)', x=f9(9.17, 4)[0] + 22, y=f9(9.17, 4)[1] - 22, size=26, color='red'))
beat(p, '''The circle function f of x, y is x squared plus y squared minus r squared. It's negative inside the circle, zero on it, and positive outside. We use its sign at a midpoint to choose pixels.''',
     T(5, 'f(x, y) = x² + y² - r²:   < 0 inside,   = 0 on,   > 0 outside', size=33, color='black'))

p = page('Midpoint Circle Algorithm', 9)
beat(p, '''Starting at zero, r, we move right one pixel each step. The next pixel is either x k plus one, y k, or x k plus one, y k minus one. Test the midpoint between them, x k plus one, y k minus half.
If the midpoint is inside, p k negative, the circle passes above it: keep y. Otherwise, the midpoint is outside: decrease y.''',
     T(0, 'candidates: (xₖ + 1, yₖ) and (xₖ + 1, yₖ - 1);  test the midpoint (xₖ + 1, yₖ - ½)', size=32, color='black'),
     T(1, 'pₖ = f(xₖ + 1, yₖ - ½)', x=220, size=36, color='black'))
beat(p, '''The rules. p zero equals five over four minus r, which we round to one minus r. If p k is negative, the next point is x k plus one, y k, and p increases by two x k plus one, plus one.
Otherwise, the next point is x k plus one, y k minus one, and p increases by two x k plus one, plus one, minus two y k plus one. Stop when x becomes greater than or equal to y.''',
     Box(180, L(3) - 10, 1500, 220, None, 'red', fill='pink'),
     T(3, 'p₀ = 5/4 - r ≈ 1 - r', x=220, y=L(3) + 30, size=36, font='bold', color='black'),
     T(4, 'if pₖ < 0:  next (xₖ + 1, yₖ),        pₖ₊₁ = pₖ + 2xₖ₊₁ + 1', x=220, y=L(4) + 30, size=34, color='black'),
     T(5, 'else:       next (xₖ + 1, yₖ - 1),    pₖ₊₁ = pₖ + 2xₖ₊₁ + 1 - 2yₖ₊₁', x=220, y=L(5) + 30, size=34, color='black'),
     T(8, 'stop when x ≥ y;  plot all 8 symmetric points;  shift by the centre (xc, yc)', size=32, color='green'))

p = page('Midpoint Circle: Worked Example', 9)
mc = midpoint_circle(CIRC_R)
oct_pts = [(0, 10)] + [(x, y) for _, x, y in mc]
g, cx, cy = PixGrid(1170, 250, 44, (0, 10), (0, 10), pix=oct_pts + [(y, x) for x, y in oct_pts if x != y])
beat(p, '''Example: radius ten, centre at the origin. Start at zero, ten. p zero is one minus ten, minus nine.''',
     T(0, 'r = 10:  start (0, 10),  p₀ = 1 - 10 = -9', size=36, color='red'))
beat(p, f'''Minus nine is negative: next is one, ten, and p becomes minus nine plus two times one plus one, minus six. Still negative: two, ten, and p is minus six plus five, minus one. Negative: three, ten, p is minus one plus seven, six.
Six is positive, so y drops: four, nine, and p is six plus nine minus eighteen, minus three. Negative: five, nine, p is eight. Positive: six, eight, p is five. Positive: seven, seven. Now x equals y, so we stop.''',
     Tab(180, L(1) + 10, [90, 120, 230, 130, 130], 52, [['k', 'pₖ', '(xₖ₊₁, yₖ₊₁)', '2xₖ₊₁', '2yₖ₊₁']] + [[k, pk, f'({x}, {y})', 2 * x, 2 * y] for k, (pk, x, y) in enumerate(mc)],
         color='blue', size=29, colors={(k + 1, 1): ('red' if pk < 0 else 'blue') for k, (pk, x, y) in enumerate(mc)}),
     *g)
beat(p, '''These pixels, in blue, form one octant. Swapping x and y gives the next octant, and the signs give the other six. So with seven computed points, we draw the whole circle. For a centre x c, y c, just add x c and y c to every point.''',
     T(12, 'one octant + swap (x, y) shown; signs give the other 6 octants', size=31, color='black'),
     T(13, 'centre (xc, yc): plot (x + xc, y + yc)', size=31, color='green'))

# ===================================================================================== CH 10: MIDPOINT ELLIPSE
p = chapter(10)

p = page('Midpoint Ellipse: Two Regions', 10)
f10 = mapper(1520, 600, 28)
beat(p, '''An ellipse centred at the origin, with radius r x along x and r y along y, satisfies r y squared x squared plus r x squared y squared minus r x squared r y squared equals zero. It has four-way symmetry, so we compute one quadrant.''',
     T(0, 'f(x, y) = ry²·x² + rx²·y² - rx²·ry²      (4-way symmetry: compute one quadrant)', size=33, color='black'),
     Ell(1520 - 8 * 28, 600 - 6 * 28, 16 * 28, 12 * 28, None, 'blue'), *Axes(f10, (-10, 10), (-8, 8), ticks=False),
     T(0, 'rx', x=1520 + 4 * 28, y=630, size=28, color='red'), T(0, 'ry', x=1530, y=600 - 3 * 28, size=28, color='red'))
beat(p, '''The quadrant has two regions. In region one, near the top, the curve is flat, with slope between zero and minus one, so we step in x. In region two, it's steep, so we step in y.
We move from region one to region two when two r y squared x becomes greater than or equal to two r x squared y.''',
     T(2, 'Region 1 (flat, |slope| < 1): step in [h:x]', size=33), T(3, 'Region 2 (steep): step in [h:y]', size=33),
     T(4, 'switch when [h:2ry²x ≥ 2rx²y]', size=34, color='black'),
     T(0, 'region 1', x=1520 + 20, y=600 - 6 * 28 - 14, size=26, color='green'), T(0, 'region 2', x=1520 + 8 * 28 + 10, y=600 - 30, size=26, color='green'))
beat(p, '''Region one starts at zero, r y, with p one zero equal to r y squared minus r x squared r y plus a quarter r x squared. If p one is negative, keep y, and add two r y squared x plus r y squared. Otherwise, decrease y, and add two r y squared x minus two r x squared y plus r y squared.''',
     T(6, 'Region 1: p1₀ = ry² - rx²·ry + rx²/4', size=33, color='red'),
     T(7, 'p1 < 0: (x + 1, y),      p1 += 2ry²x + ry²', x=220, size=31, color='black'),
     T(8, 'else:   (x + 1, y - 1),  p1 += 2ry²x - 2rx²y + ry²', x=220, size=31, color='black'))
beat(p, '''Region two starts at the last point x zero, y zero of region one, with p two zero equal to r y squared times x zero plus half, squared, plus r x squared times y zero minus one, squared, minus r x squared r y squared.
If p two is positive, keep x, decrease y, and add r x squared minus two r x squared y. Otherwise, increase x too, and add two r y squared x minus two r x squared y plus r x squared. Stop at y equals zero.''',
     T(10, 'Region 2: p2₀ = ry²(x₀ + ½)² + rx²(y₀ - 1)² - rx²·ry²', size=33, color='red'),
     T(11, 'p2 > 0: (x, y - 1),      p2 += rx² - 2rx²y', x=220, size=31, color='black'),
     T(12, 'else:   (x + 1, y - 1),  p2 += 2ry²x - 2rx²y + rx²', x=220, size=31, color='black'),
     T(13, 'use the new x, y in each update;  stop at y = 0', size=30, color='green'))

p = page('Midpoint Ellipse: Worked Example', 10)
e1, e2 = midpoint_ellipse(*ELL)
epts = [(0, 6)] + [(x, y) for _, x, y, _, _ in e1] + [(x, y) for _, x, y in e2]
g, cx, cy = PixGrid(1260, 300, 52, (0, 8), (0, 6), pix=epts)
beat(p, f'''Example: r x is eight, r y is six. So r x squared is sixty-four and r y squared is thirty-six. Start at zero, six. p one zero is thirty-six minus sixty-four times six plus sixteen, which is minus three thirty-two.''',
     T(0, 'rx = 8, ry = 6:  rx² = 64,  ry² = 36,  start (0, 6)', size=34, color='black'),
     T(1, 'p1₀ = 36 - 64·6 + 64/4 = [h:-332]', size=34, color='red'))
beat(p, f'''Region one: the points are one, six; two, six; three, six; then four, five; five, five; six, four; and seven, three. At seven, three, two r y squared x is five oh four, which is more than two r x squared y, three eighty-four. So we switch to region two.''',
     Tab(180, L(2) + 10, [80, 130, 160, 150, 150], 48, [['k', 'p1ₖ', '(x, y)', '2ry²x', '2rx²y']] + [[k, f'{pk:g}', f'({x}, {y})', a, b] for k, (pk, x, y, a, b) in enumerate(e1)],
         color='blue', size=27, fills={(7, 3): 'yellow', (7, 4): 'yellow'}))
beat(p, f'''Region two starts from seven, three. p two zero is thirty-six times seven point five squared, plus sixty-four times two squared, minus twenty-three oh four, which is minus twenty-three. Negative, so x increases: eight, two. Then p is three sixty-one, positive: eight, one. Then two ninety-seven: eight, zero. We've reached y equals zero. Done.''',
     T(0, 'p2₀ = 36(7.5)² + 64(2)² - 2304 = [h:-23]', x=900, y=L(10), size=30, color='red'),
     Tab(900, L(11), [80, 120, 150], 44, [['k', 'p2ₖ', '(x, y)']] + [[k, f'{pk:g}', f'({x}, {y})'] for k, (pk, x, y) in enumerate(e2)], color='blue', size=27),
     *g)

# ===================================================================================== CH 11: SCAN-LINE POLYGON FILL
p = chapter(11)

p = page('Scan-Line Polygon Fill', 11)
f11 = mapper(1150, 820, 52)
xs6 = scan_intersections(FILL_POLY, FILL_Y)
beat(p, '''Now filling a polygon. The scan-line method works one horizontal line at a time. For each scan line, find where it crosses the polygon's edges, sort those x values, and fill the pixels between each pair: first to second, third to fourth, and so on.''',
     T(0, 'For each scan line: find edge crossings -> [h:sort x] -> fill between pairs (1-2, 3-4, ...)', size=32, color='black'),
     *Axes(f11, (0, 12), (0, 9.5), size=20, step=2), Poly([f11(*q) for q in FILL_POLY + [FILL_POLY[0]]], 'blue', 4))
beat(p, f'''Example: this concave polygon with vertices two, two; ten, two; ten, eight; six, five; and two, eight. Take the scan line y equals six. It crosses the edges at x equals two, four point six seven, seven point three three, and ten.
So we fill from two to four point six seven, and from seven point three three to ten. The gap in the middle stays empty, because that part is outside the polygon.''',
     Ln([f11(0, 6), f11(12, 6)], 'red', 2),
     HL(f11(xs6[0], 6)[0], f11(0, 6)[1] - 12, (xs6[1] - xs6[0]) * 52, 24, 'green'), HL(f11(xs6[2], 6)[0], f11(0, 6)[1] - 12, (xs6[3] - xs6[2]) * 52, 24, 'green'),
     *[Ell(f11(x, 6)[0] - 8, f11(x, 6)[1] - 8, 16, 16, None, 'red', fill='pink') for x in xs6],
     T(2, 'y = 6 crosses at x = ' + ', '.join(f'{x:.2f}'.rstrip('0').rstrip('.') for x in xs6), size=32, color='red'),
     T(3, 'fill [2, 4.67] and [7.33, 10]', size=32, color='green'))
beat(p, '''A special case is when the scan line passes exactly through a vertex. If the two edges at that vertex go to opposite sides of the scan line, count the vertex once. If both edges are on the same side, like a peak or a valley, count it twice. This keeps the number of crossings even.''',
     T(5, 'Vertex on the scan line:', size=32, color='red'),
     T(6, 'edges on [h:opposite sides] -> count once', x=220, size=30), T(7, 'edges on the [h:same side] (peak / valley) -> count twice', x=220, size=30))

p = page('Edge Table and Active Edge List', 11)
beat(p, '''To be fast, we use coherence: from one scan line to the next, each edge's x changes by a fixed amount, one over m. So we don't recompute intersections; we just add one over m.
All edges are stored in a sorted edge table, bucketed by their lowest y. Each entry stores the edge's maximum y, the x at its lowest point, and one over m.''',
     T(0, 'Coherence: next scan line ->  [h:x = x + 1/m]  (no new intersection maths)', size=34, color='black'),
     Tab(180, L(1) + 10, [380, 200, 260, 200], 54, [['Edge', 'y max', 'x at y min', '1/m'], ['(2, 2)-(2, 8)', '8', '2', '0'], ['(10, 2)-(10, 8)', '8', '10', '0'],
                                                ['(6, 5)-(2, 8)', '8', '6', '-4/3'], ['(6, 5)-(10, 8)', '8', '6', '4/3']], color='blue', size=30))
beat(p, '''The active edge list holds only the edges that the current scan line crosses, sorted by x. At each new scan line: add edges whose lowest y is reached, remove edges whose maximum y is passed, update each x by adding one over m, sort, and fill between pairs.
For example, at y equals six, the edges from six, five have moved by four over three: to four point six seven and seven point three three.''',
     Card(L(8), ['for each scan line y:', '  add edges with ymin = y to the active edge list (AEL);', '  remove edges with ymax = y;',
                 '  sort AEL by x; fill pixels between pairs of x;', '  for each edge in AEL: x := x + 1/m;'], w=1150, label='SCAN-LINE FILL'))

p = page('Inside-Outside Tests', 11)
f11b = mapper(1250, 880, 50)
beat(p, '''How do we know if a point is inside a polygon, especially a complicated one that crosses itself? There are two rules.
The odd-even rule: draw a ray from the point to far away, and count how many edges it crosses. If the count is odd, the point is inside. If even, it's outside.''',
     T(0, '[h:Odd-even rule]: ray from the point, count edge crossings: [g:odd = inside], even = outside', size=31, color='black'),
     *Axes(f11b, (-1, 11), (-1, 9.8), ticks=False), Poly([f11b(*q) for q in STAR + [STAR[0]]], 'blue', 4),
     *[Arr(*f11b(a[0], a[1]), *f11b(b[0], b[1]), 'blue') for a, b in zip(STAR, STAR[1:] + STAR[:1])])
beat(p, '''The nonzero winding number rule: draw the ray, and for every edge it crosses, add one if the edge goes upward, and subtract one if it goes downward. If the total, the winding number, is not zero, the point is inside.''',
     T(2, '[h:Nonzero winding rule]: crossing an edge going up +1, going down -1; [g:total ≠ 0 = inside]', size=31, color='black'))
c_oe, c_w = odd_even(STAR, (5, 4)), winding(STAR, (5, 4)); a_oe, a_w = odd_even(STAR, (5, 1.5)), winding(STAR, (5, 1.5))
beat(p, f'''Take this five-pointed star. A point in one of the arms, like five, one point five: the ray crosses one edge. Odd, so inside by both rules.
Now the centre point, five, four: the ray to the right crosses two edges. Even, so the odd-even rule says outside: the centre is left empty. But both edges go the same way, so the winding number is two, not zero, and the nonzero rule says inside: the centre is filled. The two rules can give different answers for self-crossing shapes.''',
     Ell(f11b(5, 4)[0] - 9, f11b(5, 4)[1] - 9, 18, 18, None, 'red', fill='pink'), Arr(*f11b(5, 4), *f11b(11, 4), 'red'),
     Ell(f11b(5, 1.5)[0] - 9, f11b(5, 1.5)[1] - 9, 18, 18, None, 'green', fill='green'), Arr(*f11b(5, 1.5), *f11b(11, 1.5), 'green'),
     Tab(180, L(4) + 10, [300, 280, 300], 54, [['Point', 'odd-even', 'winding'], [f'arm (5, 1.5)', f'{a_oe} -> inside', f'{a_w} -> inside'],
                                             [f'centre (5, 4)', f'{c_oe} -> outside', f'{c_w} -> inside']], color='blue', size=30,
         colors={(2, 1): 'red', (2, 2): 'green'}),
     Stamp(330, L(10), 'EXAM FAVOURITE', rot=-6))

# ===================================================================================== CH 12: BOUNDARY & FLOOD FILL
p = chapter(12, 'Chapter twelve. Boundary fill and flood fill.')

p = page('4-Connected and 8-Connected', 12)
def nbgrid(x0, y0, conn):
    cells = [(1, 0), (-1, 0), (0, 1), (0, -1)] + ([(1, 1), (1, -1), (-1, 1), (-1, -1)] if conn == 8 else [])
    g, cx, cy = PixGrid(x0, y0, 70, (-1, 1), (-1, 1), pix=cells, fill='sky', num=False)
    return g + [HL(cx(0) - 33, cy(0) - 33, 66, 66, 'pink')]
beat(p, '''Fill methods spread out from a starting pixel, called the seed, inside the region. There are two ways to spread. Four-connected: from each pixel, go to the four neighbours: left, right, up, down. Eight-connected: also the four diagonal neighbours.''',
     *nbgrid(300, 330, 4), *nbgrid(900, 330, 8),
     T(0, '4-connected', x=320, y=620, size=34, font='bold', color='black'), T(0, '8-connected', x=920, y=620, size=34, font='bold', color='black'),
     T(0, 'pink = current pixel', x=1300, y=400, size=28, color='red'), T(0, 'blue = neighbours visited', x=1300, y=450, size=28, color='blue'))
beat(p, '''Eight-connected fills through diagonal gaps, so it can leak out of a region whose boundary is only four-connected. Four-connected can fail to fill narrow regions that are joined only at corners. Choose the one that matches how the boundary was drawn.''',
     T(13, '8-connected can [r:leak] through diagonal gaps; 4-connected can miss corner-joined parts', size=31, color='black'))

p = page('Boundary Fill and Flood Fill', 12)
beat(p, '''Boundary fill is used when the region is enclosed by a boundary of one colour. Start at the seed. If the current pixel is not the boundary colour, and not already filled, colour it, and call the same function for its neighbours.''',
     Card(L(0) - 10, ['Algorithm BoundaryFill4(x, y, fill, boundary)', '{ c := getpixel(x, y);', '  if (c != boundary) and (c != fill) then',
                      '  { setpixel(x, y, fill);', '    BoundaryFill4(x+1, y, ...); BoundaryFill4(x-1, y, ...);',
                      '    BoundaryFill4(x, y+1, ...); BoundaryFill4(x, y-1, ...); } }'], w=1150, label='BOUNDARY FILL (4-CONNECTED)'))
beat(p, '''Flood fill is used when the region isn't defined by one boundary colour, but by an old interior colour, maybe with a multi-coloured border. Start at the seed. If the pixel has the old colour, replace it with the new colour, and repeat for the neighbours.''',
     Card(L(7), ['Algorithm FloodFill4(x, y, newcolor, oldcolor)', '{ if getpixel(x, y) = oldcolor then', '  { setpixel(x, y, newcolor);',
                 '    FloodFill4(x+1, y, ...); FloodFill4(x-1, y, ...);', '    FloodFill4(x, y+1, ...); FloodFill4(x, y-1, ...); } }'], w=1150, label='FLOOD FILL (4-CONNECTED)'))

p = page('Boundary Fill vs Flood Fill', 12)
beat(p, '''The difference: boundary fill stops at a boundary colour. Flood fill replaces one old colour, wherever it's connected. Paint apps use flood fill in the paint bucket tool.
Both use deep recursion, which can overflow the stack for big regions. A better version fills whole horizontal runs of pixels at a time, and only pushes one seed per run onto a stack.''',
     Tab(180, 236, [380, 580, 580], 62, [['', 'Boundary fill', 'Flood fill'], ['Region defined by', 'a boundary of one colour', 'an old interior colour'],
                                         ['Stops when', 'it meets the boundary colour', 'the colour is not the old colour'], ['Border', 'single colour', 'can be multi-coloured'],
                                         ['Example', 'filling a drawn shape', 'paint bucket tool']], color='blue', size=30),
     T(8, 'Problem: deep recursion -> stack overflow.  Fix: fill [h:horizontal runs], push one seed per run', size=31, color='black'),
     Stamp(1500, L(10), '5 MARKS', rot=-6))

# ===================================================================================== CH 13: CHARACTERS & ATTRIBUTES
p = chapter(13)

p = page('Character Generation', 13)
A57 = ['01110', '10001', '10001', '11111', '10001', '10001', '10001']
beat(p, '''Characters, or letters, are drawn in two ways. In a bitmap font, also called a dot matrix font, each character is a small grid of pixels, for example five by seven. Here's the letter A. Bitmap fonts are simple and fast, but they look blocky when scaled up, and each size needs its own bitmaps.''',
     *PixGrid(1250, 290, 46, (0, 4), (0, 6), pix=[(c, 6 - r) for r, row in enumerate(A57) for c, ch in enumerate(row) if ch == '1'], fill='#1e3a8a', num=False)[0],
     T(0, '[h:Bitmap (dot matrix) font]: each character is a grid of pixels (e.g. 5 × 7)', size=32, color='black'),
     T(1, 'fast, simple;  [r:blocky when scaled], one bitmap set per size', x=220, size=30))
beat(p, '''In an outline font, also called a stroke or vector font, each character is described by lines and curves, like Bezier curves. It scales smoothly to any size, and can be rotated, but it must be scan converted each time, which takes more work. TrueType and OpenType fonts are outline fonts.''',
     T(3, '[h:Outline (stroke / vector) font]: lines and curves', size=32, color='black'),
     T(4, 'scales smoothly, rotates;  needs scan conversion  (TrueType, OpenType)', x=220, size=30),
     Stamp(330, L(7), 'COMPARE THEM', rot=-6))

p = page('Line, Area-Fill and Text Attributes', 13)
beat(p, '''Attributes are properties that change how a primitive looks. Line attributes: line type, like solid, dashed, dotted, or dash-dot; line width; the pen or brush shape; and line colour.''',
     T(0, 'Line attributes: [h:type, width, pen/brush, colour]', size=34, color='black'),
     Ln([(220, 330), (620, 330)], 'black', 4), *[Ln([(220 + 40 * k, 390), (220 + 40 * k + 26, 390)], 'black', 4) for k in range(10)],
     *[Ln([(222 + 20 * k, 450), (228 + 20 * k, 450)], 'black', 5) for k in range(20)],
     *[Ln([(220 + 60 * k, 510), (220 + 60 * k + 30, 510)], 'black', 4) for k in range(7)], *[Ln([(262 + 60 * k, 510), (268 + 60 * k, 510)], 'black', 5) for k in range(7)],
     T(0, 'solid', x=660, y=340, size=28), T(0, 'dashed', x=660, y=400, size=28), T(0, 'dotted', x=660, y=460, size=28), T(0, 'dash-dot', x=660, y=520, size=28),
     Ln([(900, 330), (1300, 330)], 'black', 2), Ln([(900, 400), (1300, 400)], 'black', 6), Ln([(900, 480), (1300, 480)], 'black', 12),
     T(0, 'width 1, 3, 6', x=1340, y=410, size=28))
beat(p, '''Area-fill attributes: the fill style, which can be hollow, solid, or a pattern like hatching; and the fill colour. Soft fill blends the fill colour with the background near the edges.''',
     T(9, 'Area-fill attributes: style [h:hollow / solid / pattern (hatch)], fill colour, soft fill', size=32, color='black'),
     Box(220, L(10) - 10, 160, 100, None, 'black'), Box(420, L(10) - 10, 160, 100, None, 'black', fill='#1e3a8a'),
     Box(620, L(10) - 10, 160, 100, None, 'black'), *[Ln([(620 + 20 * k, L(10) + 90), (620 + 20 * k + 40, L(10) - 10)], 'black', 2) for k in range(6)],
     T(0, 'hollow', x=250, y=L(12) + 10, size=26), T(0, 'solid', x=460, y=L(12) + 10, size=26), T(0, 'pattern', x=650, y=L(12) + 10, size=26))
beat(p, '''Character attributes: the font, or typeface; the size, meaning character height and width; colour; spacing between characters; the character up vector, which sets the tilt; the text path, right, left, up or down; and the alignment. Plus styles like bold, italic and underline.''',
     T(0, 'Text attributes:', x=900, y=L(10), size=32, color='red'),
     T(0, 'font · size (height, width) · colour · spacing', x=900, y=L(11), size=28),
     T(0, 'up vector (tilt) · text path · alignment', x=900, y=L(12), size=28),
     T(0, 'bold · italic · underline', x=900, y=L(13), size=28))

# ===================================================================================== CH 14: ALIASING
p = chapter(14)

p = page('Aliasing', 14)
jag = [(x, round(1 + .45 * x)) for x in range(0, 13)]
beat(p, '''A true line or curve is continuous, but pixels are samples at fixed points. This sampling causes distortion called aliasing. The most familiar effect is the jaggies, the staircase look of slanted lines and curved edges.''',
     T(0, '[h:Aliasing]: distortion caused by sampling a continuous picture at discrete pixels (low sampling rate)', size=31, color='black'),
     *PixGrid(1000, 300, 44, (0, 12), (0, 7), pix=jag, line=(0, 1, 12, 6.4), num=False)[0],
     T(0, 'jaggies (staircase)', x=1220, y=690, size=30, color='red'))
beat(p, '''Aliasing has several effects. Jagged edges. Small objects that fall between pixel centres can disappear. Thin objects can break into pieces. In animation, edges crawl and small objects flicker. And fine repeating patterns can produce false patterns, called moire patterns.''',
     *Bul(2, 'jagged (staircase) edges', size=32), *Bul(3, 'small objects disappear between samples', size=32),
     *Bul(4, 'thin objects break up', size=32), *Bul(5, 'crawling edges, flicker in animation', size=32), *Bul(6, 'moire (false) patterns', size=32))
beat(p, '''Why does it happen? The picture has more detail, or higher frequencies, than the pixels can capture. The Nyquist rule says the sampling rate must be at least twice the highest frequency in the picture. Pixels are often not enough for sharp edges.''',
     T(11, 'Cause: [h:undersampling].  Nyquist: sampling rate ≥ 2 × highest frequency', size=33, color='black'))

p = page('Anti-aliasing: The Idea', 14)
beat(p, '''Anti-aliasing means reducing these effects. The syllabus asks only for the ideas, not an algorithm. First idea: increase the resolution, but this costs memory and still has jaggies, only smaller.
Second, supersampling, or post-filtering: compute the picture at a higher resolution, with several samples per pixel, and average them to get each pixel's colour.''',
     *Bul(0, '[h:Higher resolution]: smaller jaggies, but costly; never removes them', size=32),
     *Bul(1, '[h:Supersampling] (post-filtering): several samples per pixel, then average', size=32))
beat(p, '''Third, area sampling, or pre-filtering: treat the line as having width, and set each pixel's intensity in proportion to how much of the pixel the line covers. A pixel half covered gets half intensity.
Fourth, pixel phasing: shift the pixel positions by a fraction of a pixel to place them closer to the true line.''',
     *Bul(3, '[h:Area sampling] (pre-filtering): intensity ∝ area of the pixel covered by the line', size=32),
     *Bul(4, '[h:Pixel phasing]: shift pixel positions by a fraction of a pixel', size=32),
     *[Swatch(300 + 70 * k, L(7), 70, 70, c) for k, c in enumerate(['#ffffff', '#d9d9d9', '#8c8c8c', '#262626', '#262626', '#8c8c8c', '#d9d9d9', '#ffffff'])],
     T(0, 'edge pixels get in-between greys -> edge looks smooth', x=300, y=L(9) + 20, size=28, color='green'))
beat(p, '''The result: edges get some grey pixels in between, so to our eyes they look smooth, even though the pixels are the same size.''',
     Stamp(1500, L(11), 'NO ALGORITHM NEEDED', rot=-6, size=30))
