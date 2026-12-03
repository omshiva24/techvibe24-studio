# ===================================================================================== CH 33: ANIMATION
p = chapter(33, 'Unit six. Chapter thirty-three. Computer animation.')
def fit(pts, x, y, w, h, color='blue', width=3):
    '''draw turtle points (None = pen up) scaled uniformly into the box x, y, w, h (y grows upwards)'''
    q = [a for a in pts if a]; xs = [a[0] for a in q]; ys = [a[1] for a in q]
    sx = w / max(1e-9, max(xs) - min(xs)); sy = h / max(1e-9, max(ys) - min(ys)); s = min(sx, sy)
    ox = x + (w - (max(xs) - min(xs)) * s) / 2; oy = y + h - (h - (max(ys) - min(ys)) * s) / 2
    runs, cur = [], []
    for a in pts:
        if a is None:
            if len(cur) > 1: runs.append(cur)
            cur = []
        else: cur.append((ox + (a[0] - min(xs)) * s, oy - (a[1] - min(ys)) * s))
    if len(cur) > 1: runs.append(cur)
    return [Poly(r, color, width) for r in runs]

p = page('Design of Animation Sequences', 33)
beat(p, '''Animation means showing a sequence of pictures fast enough that we see motion. Film uses twenty-four frames a second, and video uses about thirty. Designing an animation sequence has four stages.
One, the storyboard: an outline of the action, as a series of rough sketches, like a comic strip. Two, object definitions: each object's shape and its movements are described.''',
     T(0, 'Animation: pictures shown fast enough to see motion (film 24 frames/s, video ~30)', size=33, color='black'),
     *Bul(1, '1. [h:Storyboard]: outline of the action, rough sketches', size=32), *Bul(2, '2. [h:Object definitions]: shapes and movements of each object', size=32))
beat(p, '''Three, key-frame specifications: a key frame is a detailed drawing at an important moment of the motion. Four, generation of in-between frames: the frames between the key frames, which the computer can create by interpolation.''',
     *Bul(3, '3. [h:Key-frame specifications]: detailed drawings at important moments', size=32),
     *Bul(4, '4. [h:In-between frames]: frames between key frames (computer interpolates)', size=32),
     *Flow(220, 620, ['Storyboard', 'Object definitions', 'Key frames', 'In-betweens'], w=320, h=80, gap=70, size=28, fill='sky'))
beat(p, '''A quick numerical: a one-minute film at twenty-four frames a second needs sixty times twenty-four, which is one thousand four hundred and forty frames. If every sixth frame is a key frame, with five in-betweens after it, we draw only fourteen forty divided by six, two hundred and forty key frames, and the computer makes the rest.''',
     T(12, '1 minute × 24 frames/s = [h:1440 frames];  1 key + 5 in-betweens -> 1440 / 6 = [h:240 key frames]', size=31, color='black'))

p = page('Animation Functions and Raster Animation', 33)
beat(p, '''Animation software provides general functions: for storing and managing objects, for the motion of objects and the camera, for rendering the surfaces, and for generating the in-between frames automatically.''',
     T(0, 'Animation functions: object management · object + camera motion · rendering · in-between generation', size=31, color='black'))
beat(p, '''Raster animation is real-time animation done directly on the frame buffer. One method is block transfer: copy a rectangular block of pixels, a sprite, to a new position in each frame. Double buffering draws the next frame in a hidden buffer, then swaps, so we never see a half-drawn frame.''',
     *Bul(2, '[h:Block transfer (bitblt)]: move a rectangle of pixels each frame', size=32),
     *Bul(3, '[h:Double buffering]: draw in a hidden buffer, then swap (no flicker)', size=32))
beat(p, '''Another clever trick is colour-table animation. Draw the object at all its positions at once, each in a different lookup-table entry. Then, in each frame, set one entry to the object's colour and the others to the background colour. By just changing the table, the object appears to move, without redrawing any pixels.''',
     *Bul(5, '[h:Colour-table animation]: object drawn at all positions with different table entries;', size=32),
     T(6, 'switch one entry on per frame -> object appears to move, no pixels redrawn', x=254, size=30),
     *[Swatch(300 + 170 * k, L(8), 120, 80, '#1e3a8a' if k == 2 else '#f3efe2', f'entry {k}', 22) for k in range(6)],
     T(0, 'frame 3: only entry 2 shows the object colour', x=300, y=L(10) + 30, size=28, color='green'))

p = page('Key-Frame Systems and Motion Specification', 33)
beat(p, '''A key-frame system lets the animator draw key frames, and the computer generates the in-betweens. Complex motion needs more key frames. Objects can also change shape between key frames, which is morphing, our next chapter.''',
     T(0, '[h:Key-frame system]: animator draws key frames; computer makes the in-betweens', size=33, color='black'))
beat(p, '''How do we describe motion? Direct motion specification: we give the rotation angles and translations directly, like a formula for a bouncing ball. Goal-directed systems: we give the goal, like walk to the door, and the system works out the motion.''',
     *Bul(2, '[h:Direct]: give angles and translations (e.g. bouncing ball formula)', size=32),
     *Bul(3, '[h:Goal-directed]: give the goal ("walk to the door"); the system plans the motion', size=32))
beat(p, '''Kinematics: we give positions, velocities and accelerations, without the forces. Inverse kinematics works backwards: give the final position of a hand, and the system finds the joint angles of the arm. Dynamics: we give the forces and masses, and physics, force equals mass times acceleration, decides the motion: very realistic for falling and colliding objects.''',
     *Bul(5, '[h:Kinematics]: positions, velocities, accelerations (no forces)', size=32),
     *Bul(6, '[h:Inverse kinematics]: give the end position -> find the joint angles', size=32),
     *Bul(7, '[h:Dynamics]: forces + masses, F = m·a (physics-based, realistic)', size=32),
     Stamp(1500, L(9), '5 MARKS', rot=-6))

# ===================================================================================== CH 34: MORPHING & TWEENING
p = chapter(34)

p = page('Tweening: In-Between Frames', 34)
tw = tween((0, 0), (100, 50), 4)
fTw = mapper(1000, 800, 7.5)
beat(p, '''Tweening, short for in-betweening, creates the frames between two key frames by interpolation. For linear tweening, the position at fraction t of the way is P zero plus t times P one minus P zero.''',
     T(0, '[h:Tweening]: P(t) = P₀ + t · (P₁ - P₀),   t = k / n  for the k-th of n intervals', size=35, color='black'))
beat(p, '''Example: an object moves from zero, zero in key frame one, to a hundred, fifty in key frame two, with three in-between frames. That makes four equal steps, so t is a quarter, a half and three quarters. The in-betweens are twenty-five, twelve point five; fifty, twenty-five; and seventy-five, thirty-seven point five.''',
     T(2, 'Key frames (0, 0) -> (100, 50), 3 in-betweens  ->  t = ¼, ½, ¾', size=32, color='red'),
     Tab(180, L(3), [140, 160, 280], 50, [['frame', 't', 'position']] + [[f, f'{f}/4', f'({x:g}, {y:g})'] for f, x, y in tw], color='blue', size=29,
         fills={(1, 2): 'grey', (5, 2): 'grey'}),
     *Axes(fTw, (-5, 112), (-5, 55), ticks=False),
     *[Ell(fTw(x, y)[0] - 14, fTw(x, y)[1] - 14, 28, 28, None, 'blue' if f in (0, 4) else 'green', fill='sky' if f in (0, 4) else 'green') for f, x, y in tw])
beat(p, '''Linear tweening moves at constant speed, which looks mechanical. Real objects speed up when they start and slow down when they stop.''',
     T(13, 'Constant speed looks [r:mechanical]; real objects speed up and slow down', size=32, color='black'))

p = page('Ease In and Ease Out', 34)
ez = ease_in_out(3)
beat(p, '''To simulate acceleration, we space the in-betweens unequally. For speeding up only, use one minus cos theta, with theta from zero to ninety degrees: steps get bigger. For slowing down only, use sin theta: steps get smaller. For both, speeding up and then slowing down, use one minus cos theta, over two, with theta from zero to a hundred and eighty degrees.''',
     T(0, 'speed up: 1 - cos θ   ·   slow down: sin θ   ·   both: (1 - cos θ)/2,  θ from 0 to π', size=32, color='black'))
beat(p, f'''Example: three in-betweens with ease in and ease out, from zero to a hundred. Theta is forty-five, ninety and one hundred thirty-five degrees. The fractions are zero point one four six, zero point five, and zero point eight five four. So the positions are fourteen point six, fifty and eighty-five point four: small steps at the start and end, a big step in the middle.''',
     Tab(180, L(2), [200, 220, 260], 52, [['frame', 'θ', 'fraction', ]] + [[k, f'{45 * k}°', f'{v:g}'] for k, v in enumerate(ez)], color='blue', size=30),
     *[Ell(300 + v * 1200 - 14, 820 - 14, 28, 28, None, 'green', fill='green') for v in ez], Ln([(300, 820), (1500, 820)], 'grey', 2),
     *[T(0, f'{100 * v:.1f}'.rstrip('0').rstrip('.'), x=300 + v * 1200 - 24, y=880, size=26, color='black') for v in ez],
     T(0, 'positions (0 to 100): small steps at the ends, big in the middle', x=300, y=760, size=28, color='green'))

p = page('Morphing', 34)
mo1 = morph_edges(3, 4); mo2 = morph_edges(5, 8)
beat(p, '''Morphing, from metamorphosis, changes one shape smoothly into another. Between key frames, we interpolate the vertex positions. But first, both key frames must have the same number of vertices and edges.''',
     T(0, '[h:Morphing]: one shape changes smoothly into another; interpolate the vertices', size=34, color='black'))
beat(p, '''The rule to equalise the edges. Let L max and L min be the larger and smaller numbers of edges. N e is L max mod L min, and N s is the integer part of L max over L min. Divide N e edges of the smaller key frame into N s plus one sections, and divide the remaining edges into N s sections.''',
     T(2, 'Nₑ = L_max mod L_min,   Nₛ = int(L_max / L_min)', size=34, color='black'),
     T(3, 'split [h:Nₑ] edges of the smaller frame into Nₛ + 1 parts; the rest into Nₛ parts', size=32, color='black'))
beat(p, f'''Example: a triangle, three edges, morphing into a quadrilateral, four edges. N e is four mod three, one. N s is the integer part of four over three, one. So split one edge of the triangle into two sections, and keep the other two edges whole. Now both have four edges, and we can match the vertices.
Another: five edges to eight. N e is three, N s is one: split three edges in two, keep two whole: six plus two, eight edges.''',
     T(5, f'3 -> 4 edges:  Nₑ = 4 mod 3 = {mo1[0]},  Nₛ = {mo1[1]}  ->  split 1 edge in 2:  {mo1[2]} edges', size=31, color='red'),
     T(6, f'5 -> 8 edges:  Nₑ = 8 mod 5 = {mo2[0]},  Nₛ = {mo2[1]}  ->  3 edges in 2, 2 edges whole:  {mo2[2]} edges', size=31, color='red'),
     Poly([(300, 900), (600, 900), (450, 680), (300, 900)], 'blue', 4), Ell(450 - 10, 900 - 10, 20, 20, None, 'red', fill='pink'),
     T(0, 'added vertex', x=380, y=950, size=24, color='red'), Arr(660, 800, 860, 800, 'black', 'in-betweens', ly=-16),
     Poly([(920, 680), (1220, 680), (1220, 920), (920, 920), (920, 680)], 'green', 4),
     T(0, 'triangle (3 + 1 vertex) -> square', x=1260, y=820, size=26, color='green'))
beat(p, '''Image morphing, like turning one face into another in films, also warps the pictures so features line up, and cross-dissolves their colours.''',
     T(14, 'Image morphing: warp + cross-dissolve (faces in films)', size=30, color='green'))

# ===================================================================================== CH 35: TILING & RECURSIVE CURVES
p = chapter(35, 'Chapter thirty-five. Computer graphics realism: tiling the plane, and recursively defined curves.')

p = page('Tiling the Plane', 35)
def tri_tiles(x0, y0, s, n, m):
    h = s * math.sqrt(3) / 2; out = []
    for r in range(m):
        out.append(Ln([(x0, y0 + r * h), (x0 + n * s, y0 + r * h)], 'blue', 2))
    out.append(Ln([(x0, y0 + m * h), (x0 + n * s, y0 + m * h)], 'blue', 2))
    for k in range(-m, n + 1):
        for r in range(m):
            xa = x0 + k * s + (r % 2) * s / 2
            for xx, d in [(xa, 1), (xa + s, -1)]:
                a, b = (xx, y0 + r * h), (xx + d * s / 2 * (1 if r % 2 == 0 else -1) * 0 + (s / 2 if (d == 1) == (r % 2 == 0) else -s / 2), y0 + (r + 1) * h)
                if x0 - 1 <= a[0] <= x0 + n * s + 1 and x0 - 1 <= b[0] <= x0 + n * s + 1: out.append(Ln([a, b], 'blue', 2))
    return out
def hex_tiles(x0, y0, r, n, m):
    out = []
    for i in range(n):
        for j in range(m):
            cx = x0 + i * 1.5 * r; cy = y0 + j * math.sqrt(3) * r + (i % 2) * math.sqrt(3) / 2 * r
            out.append(Poly([(cx + r * math.cos(math.radians(60 * k)), cy + r * math.sin(math.radians(60 * k))) for k in range(7)], 'blue', 2))
    return out
beat(p, '''Tiling, or tessellation, means covering the whole plane with shapes, with no gaps and no overlaps, like floor tiles. A regular tiling uses copies of one regular polygon.
Only three regular polygons can do it: triangles, squares and hexagons. Why? At each corner, the angles must add up to three sixty. A triangle's angle is sixty, and six fit. A square's is ninety, and four fit. A hexagon's is one twenty, and three fit. A pentagon's is one hundred and eight, and three sixty over one oh eight is not a whole number, so it leaves gaps.''',
     T(0, '[h:Tiling (tessellation)]: cover the plane, no gaps, no overlaps', size=34, color='black'),
     T(1, 'regular tilings: angle must divide 360°:  triangle 60° (6) · square 90° (4) · hexagon 120° (3)', size=30, color='black'),
     T(2, 'pentagon 108°: 360 / 108 = 3.33  ->  [r:gaps]', size=30, color='red'),
     *[Ln([(220 + 60 * i, 380), (220 + 60 * i, 620)], 'blue', 2) for i in range(6)], *[Ln([(220, 380 + 60 * j), (520, 380 + 60 * j)], 'blue', 2) for j in range(5)],
     *hex_tiles(1250, 420, 50, 5, 3),
     *[Poly([(640 + 80 * i + (40 if j % 2 else 0), 620 - 69 * j), (720 + 80 * i + (40 if j % 2 else 0), 620 - 69 * j), (680 + 80 * i + (40 if j % 2 else 0), 620 - 69 * (j + 1)), (640 + 80 * i + (40 if j % 2 else 0), 620 - 69 * j)], 'blue', 2) for i in range(5) for j in range(3)],
     T(0, 'squares', x=300, y=680, size=26, color='blue'), T(0, 'triangles', x=760, y=680, size=26, color='blue'), T(0, 'hexagons', x=1400, y=700, size=26, color='blue'))
beat(p, '''Semi-regular, or Archimedean, tilings use two or more regular polygons, with the same arrangement at every corner. There are eight of them, for example octagons with squares, written four, eight, eight. Graphics uses tilings for textures, wallpapers and patterns, made by repeating one motif with translations, rotations and reflections.''',
     T(13, '[h:Semi-regular]: 2+ regular polygons, same at every vertex: 8 kinds (e.g. 4.8.8 octagons + squares)', size=30, color='black'),
     T(14, 'Used for textures, wallpapers, Escher art: repeat a motif by translation, rotation, reflection', size=29, color='green'))

p = page('Recursive Curves: C Curve and Dragon', 35)
cpts = turtle(lsystem('F', {'F': '+F--F+'}, 8), 45)
dpts = turtle(lsystem('FX', {'X': 'X+YF+', 'Y': '-FX-Y'}, 9), 90)
beat(p, '''A recursively defined curve is made by replacing every line segment with a smaller pattern, again and again. Each round is one level, or order, of the curve.
The C curve, or Levy C curve: replace each segment by two segments, each one over root two as long, bent at a right angle, like a tent. Repeat. After many levels, the shape looks like the letter C.''',
     T(0, 'Recursive curve: [h:replace every segment by a smaller pattern], repeatedly (order n)', size=33, color='black'),
     T(1, '[h:C curve]: segment -> 2 segments, length × 1/√2, at a right angle (a tent)', size=31, color='black'),
     Ln([(220, 520), (420, 520)], 'blue', 3), Arr(440, 500, 500, 500, 'black'), Ln([(520, 520), (620, 420), (720, 520)], 'blue', 3),
     T(0, 'order 0 -> order 1', x=300, y=580, size=26, color='grey'),
     *fit(cpts, 220, 620, 560, 320, 'blue', 2), T(0, 'C curve, order 8', x=380, y=990, size=26, color='blue'))
beat(p, '''The dragon curve uses the same tent idea, but the tents alternate sides: left, right, left, right along the curve. It never crosses itself, and the result looks like a dragon. Both curves have fractal dimension two.''',
     T(0, '[h:Dragon curve]: same tents, alternating left / right', x=1000, y=L(2), size=30, color='black'),
     *fit(dpts, 1000, 420, 700, 520, 'red', 2), T(0, 'dragon curve, order 9', x=1200, y=990, size=26, color='red'))

p = page('Space-Filling Curves', 35)
hpts = turtle(lsystem('A', {'A': '+BF-AFA-FB+', 'B': '-AF+BFB+FA-'}, 4), 90)
h2 = turtle(lsystem('A', {'A': '+BF-AFA-FB+', 'B': '-AF+BFB+FA-'}, 2), 90)
beat(p, '''A space-filling curve is a line that, at higher and higher orders, passes through every point of a square. In the limit, a one-dimensional line fills a two-dimensional area: its dimension is two.
The Hilbert curve: order one is a U shape through the four quarters of the square. For each next order, each quarter gets a smaller copy, rotated so that the copies join end to end.''',
     T(0, '[h:Space-filling curve]: as the order grows, it passes through every point of a square (D = 2)', size=31, color='black'),
     *fit(h2, 300, 400, 300, 300, 'blue', 4), T(0, 'Hilbert, order 2', x=340, y=760, size=26, color='blue'),
     *fit(hpts, 900, 320, 500, 500, 'green', 2), T(0, 'Hilbert, order 4', x=1060, y=868, size=26, color='green'))
beat(p, '''The Peano curve is another space-filling curve, which divides the square into nine parts instead of four. These curves are used in graphics and in computing, for example to store images so that nearby pixels stay nearby in memory.''',
     T(13, '[h:Peano curve]: 9 parts instead of 4.  Used to order pixels so neighbours stay close in memory', size=30, color='black'))

# ===================================================================================== CH 36: FRACTALS & TURTLE GRAPHICS
p = chapter(36, 'Chapter thirty-six. Fractals, grammar-based models, and turtle graphics.')

p = page('Fractals and Fractal Dimension', 36)
beat(p, '''A fractal is a shape with detail at every scale: zoom in, and you see similar detail again. This is called self-similarity. Fractals are made by repeating a simple rule, and they model natural things like coastlines, mountains, trees and clouds, which ordinary geometry can't describe well.''',
     T(0, '[h:Fractal]: detail at every scale ([h:self-similar]); made by repeating a rule', size=34, color='black'),
     T(1, 'models coastlines, mountains, trees, clouds', x=220, size=31))
beat(p, '''A fractal's dimension can be a fraction. If a shape is made of N copies of itself, each scaled by a factor s, its dimension D is log N over log of one over s.
Check with normal shapes: a line is two halves: log two over log two, dimension one. A square is four halves: log four over log two, dimension two.''',
     T(3, '[h:D = log N / log(1/s)]     (N copies, each scaled by s)', size=38, color='black'),
     T(4, 'line: N = 2, s = ½ -> D = 1      square: N = 4, s = ½ -> D = 2', x=220, size=32))
beat(p, f'''Now the Koch curve: four copies, each one third the size. D is log four over log three, one point two six. More than a line, less than an area. The Sierpinski triangle: three copies, each half size: log three over log two, one point five eight five.''',
     Tab(180, L(6), [430, 160, 160, 520], 56, [['Shape', 'N', 's', 'D = log N / log(1/s)'], ['Koch curve', '4', '1/3', f'log 4 / log 3 = {frac_dim(4, 1 / 3)}'],
                                             ['Sierpinski triangle', '3', '1/2', f'log 3 / log 2 = {frac_dim(3, .5)}'], ['C curve, dragon', '2', '1/√2', f'log 2 / log √2 = {frac_dim(2, 1 / math.sqrt(2)):g}']],
         color='blue', size=30))
beat(p, '''Fractals come in types: self-similar, where parts are exact scaled copies, like the Koch curve. Statistically self-similar, where random changes are added, like fake mountains. And self-squaring fractals, made by repeating a function like z squared plus c: the famous Mandelbrot set.''',
     T(11, 'Types: [h:self-similar] (Koch) · [h:statistically self-similar] (random mountains) · [h:self-squaring] (Mandelbrot: z -> z² + c)', size=28, color='black'),
     Stamp(1500, L(13), 'MOST ASKED', rot=-6))

p = page('The Koch Curve and Snowflake', 36)
per = [round(3 * (4 / 3) ** n, 2) for n in range(4)]
beat(p, '''The Koch curve. Start with a line. Divide it into three equal parts, and replace the middle part with two sides of an equilateral triangle. Now there are four segments, each one third as long. Repeat for every segment.''',
     T(0, 'Each step: middle third -> two sides of an equilateral triangle:  1 segment -> [h:4 segments, each 1/3]', size=30, color='black'),
     *[x for n in range(4) for x in fit(turtle(lsystem('F', {'F': 'F+F--F+F'}, n), 60), 220 + 400 * n, 330, 340, 110, 'blue', 3)],
     *[T(0, f'order {n}', x=330 + 400 * n, y=480, size=26, color='grey') for n in range(4)])
beat(p, f'''Each step multiplies the length by four thirds, so the length grows forever: the curve has infinite length. The Koch snowflake starts from a triangle with side one. Its perimeter goes three, four, five point three three, seven point one one, and grows without limit. But its area stays finite: eight fifths of the original triangle. An infinite boundary around a finite area!''',
     T(6, 'length × 4/3 each step  ->  [h:infinite length]', size=32, color='black'),
     T(7, f'snowflake perimeter (side 1): {", ".join(str(v) for v in per)}, ...  -> ∞', size=32),
     T(8, 'area stays finite: 8/5 of the starting triangle', size=32, color='green'),
     *fit(turtle(lsystem('F--F--F', {'F': 'F+F--F+F'}, 3), 60), 1300, 560, 380, 380, 'blue', 2), T(0, 'Koch snowflake', x=1400, y=990, size=26, color='blue'))

p = page('Grammar-Based Models: L-Systems', 36)
k1 = lsystem('F', {'F': 'F+F--F+F'}, 1)
beat(p, '''Grammar-based models describe shapes with rewriting rules, like a grammar for a language. The best known are L-systems, from the biologist Lindenmayer. An L-system has an alphabet of symbols, a starting string called the axiom, and production rules. At each step, every symbol is replaced at the same time.''',
     T(0, '[h:L-system]: alphabet + [h:axiom] (start) + [h:production rules]; rewrite all symbols at once', size=33, color='black'))
beat(p, f'''The Koch curve as an L-system: the axiom is F, and the rule is F becomes F plus F minus minus F plus F, with an angle of sixty degrees. After one step, the string is F plus F minus minus F plus F. After two steps, each F is replaced again, giving sixteen F's.''',
     T(2, 'Koch:  axiom F,   F -> F+F--F+F,   angle 60°', size=34, color='red'),
     T(3, f'step 1: [h:{k1}]      step 2: 16 F\'s', x=220, size=32, color='black'))
plant = turtle(lsystem('F', {'F': 'F[+F]F[-F]F'}, 3), 25.7, start=90)
beat(p, '''With brackets, we can draw branching plants. The left bracket saves the turtle's position and direction, and the right bracket returns to it. The rule F becomes F, bracket plus F, F, bracket minus F, F, with an angle of about twenty-six degrees, grows this little plant after three steps.''',
     T(5, 'Plants:  F -> F[+F]F[-F]F,   angle 25.7°   ([ = save position, ] = return)', size=32, color='green'),
     *fit(plant, 1250, 420, 420, 560, 'green', 2))

p = page('Turtle Graphics', 36)
sqp = turtle('F+F+F+F', 90)
beat(p, '''Turtle graphics draws by moving an imaginary turtle with a pen. The turtle has a position and a heading. F means move forward one step and draw a line. Small f means move forward without drawing. Plus means turn left by the angle delta, and minus means turn right. Brackets save and restore the turtle's state.''',
     Tab(180, 236, [200, 640], 58, [['Command', 'Meaning'], ['F', 'move forward, drawing a line'], ['f', 'move forward without drawing'],
                                   ['+', 'turn left by δ'], ['-', 'turn right by δ'], ['[  ]', 'save / restore position + heading']], color='blue', size=30))
beat(p, '''Example: with delta equal to ninety degrees, F plus F plus F plus F draws a square: forward, turn, forward, turn, forward, turn, forward. Turtle graphics is how L-system strings become pictures: we read the string, symbol by symbol, as turtle commands. It started in the Logo language, used to teach children programming.''',
     T(8, 'F+F+F+F  with δ = 90°  ->  a square', size=34, color='red'), *fit(sqp, 1200, 300, 260, 260, 'blue', 5),
     T(9, 'L-system string -> read as turtle commands -> picture  (Logo language)', size=32, color='black'),
     Stamp(1500, L(11), '5 MARKS', rot=-6))

# ===================================================================================== CH 37: RAY TRACING
p = chapter(37)

p = page('Ray Tracing: The Idea', 37)
beat(p, '''Ray tracing makes the most realistic pictures. Instead of following light from the lamps, which is wasteful, it traces rays backwards: from the eye, through each pixel of the screen, into the scene.
For each ray, find the nearest object it hits. That object's colour at that point becomes the pixel's colour.''',
     T(0, 'Trace rays [h:backwards]: eye -> through each pixel -> into the scene; nearest hit gives the colour', size=31, color='black'),
     Ell(220, 560, 30, 30, None, 'black', fill='#1f2937'), T(0, 'eye', x=210, y=630, size=26, color='black'),
     *[Ln([(520, 400 + 40 * k), (520, 400 + 40 * k)], 'grey', 1) for k in range(1)],
     *[Ln([(520 + 30 * i, 400), (520 + 30 * i, 760)], 'grey', 1) for i in range(4)], *[Ln([(520, 400 + 40 * j), (610, 400 + 40 * j)], 'grey', 1) for j in range(10)],
     T(0, 'screen (pixels)', x=470, y=800, size=26, color='grey'),
     Ell(1050, 450, 260, 260, None, 'blue', fill='sky'), Arr(250, 575, 1060, 560, 'red', 'primary ray', ly=-16),
     Ell(1450, 240, 50, 50, None, 'black', fill='yellow'), T(0, 'light', x=1510, y=275, size=26, color='black'),
     Arr(1062, 556, 1452, 280, 'green', 'shadow ray', ly=-16))
beat(p, '''At the hit point, we compute the colour with the illumination model. Then we send a shadow ray towards each light. If something blocks it, the point is in shadow from that light.
If the surface is shiny, we send a reflected ray; if it's transparent, a refracted ray. Each of these rays is traced in the same way, recursively, building a ray tree, until a depth limit.''',
     T(14, 'At each hit: illumination · [h:shadow ray] to each light · [h:reflected] + [h:refracted] rays (recursive ray tree)', size=28, color='black'))

p = page('Ray-Sphere Intersection: Worked Example', 37)
dvec, bb, cc, disc, hit = ray_sphere(*RAY)
t1, t2, Ph, Nh = hit
beat(p, '''The most common calculation in ray tracing is where a ray hits a sphere. A ray from the origin point O, in the unit direction d, is P of t equals O plus t d. A sphere with centre C and radius r is all points with P minus C squared equals r squared.
Substitute, and we get a quadratic: t squared plus b t plus c equals zero, where b is two times d dot O minus C, and c is the length of O minus C squared, minus r squared.''',
     T(0, 'Ray: P(t) = O + t·d  (|d| = 1)      Sphere: |P - C|² = r²', size=34, color='black'),
     T(1, '[h:t² + b·t + c = 0],   b = 2 d·(O - C),   c = |O - C|² - r²', size=34, color='black'),
     T(2, 'b² - 4c < 0: miss  ·  = 0: touches  ·  > 0: two hits, take the [h:smaller positive t]', size=31))
beat(p, f'''Example: O is the origin. The direction is zero, three, four; its length is five, so the unit direction d is zero, zero point six, zero point eight. The sphere has centre zero, five, ten and radius three.
O minus C is zero, minus five, minus ten. b is two times zero point six times minus five plus zero point eight times minus ten, which is two times minus eleven, minus twenty-two. c is twenty-five plus a hundred minus nine, one hundred and sixteen.''',
     T(4, 'O = (0, 0, 0),  D = (0, 3, 4) -> d = (0, 0.6, 0.8);   C = (0, 5, 10),  r = 3', size=31, color='red'),
     T(5, f'O - C = (0, -5, -10);  b = 2(0.6·(-5) + 0.8·(-10)) = 2(-11) = {bb:g};   c = 25 + 100 - 9 = {cc:g}', x=220, size=30, color='black'))
beat(p, f'''The discriminant is twenty-two squared minus four times one sixteen: four eighty-four minus four sixty-four, which is twenty. Positive, so the ray hits the sphere twice. t is twenty-two minus root twenty, over two: eight point seven six. The other is thirteen point two four, the exit point.
The hit point is t times d: zero, five point two six, seven point zero one. And the normal there, P minus C over r, is zero, zero point zero eight six, minus zero point nine nine six. We use this normal in the illumination model to colour the pixel.''',
     T(7, f'b² - 4c = 484 - 464 = {disc:g} > 0  ->  two hits', x=220, size=31, color='black'),
     T(8, f't = (22 - √20) / 2 = [h:{t1}]   (exit: {t2})', x=220, size=31, color='black'),
     T(9, f'hit point P = t·d = {Ph}', x=220, size=31, color='black'),
     T(10, f'normal N = (P - C) / r = {Nh}', x=220, size=31, color='green'),
     Stamp(1500, L(12), 'NUMERICAL', rot=-6))

p = page('Ray Tracing: Pros and Cons', 37)
beat(p, '''Ray tracing gives shadows, mirror reflections, transparent refraction, and hidden surface removal, all from one simple idea. That's why films use it, and modern graphics cards now do it in real time.
But it's slow: every pixel needs at least one ray, and every ray must be tested against many objects. Speed-ups include bounding volumes, simple boxes or spheres around complex objects, and dividing space into cells so each ray tests only nearby objects.''',
     Tab(180, 236, [560, 980], 60, [['Advantages', 'Disadvantages / fixes'], ['shadows, reflection, refraction', 'slow: many ray-object intersection tests'],
                                   ['hidden surfaces removed automatically', 'fix: bounding volumes, space subdivision'],
                                   ['very realistic images', 'aliasing: fix by several rays per pixel (supersampling)'],
                                   ['simple, general idea', 'distributed ray tracing for soft shadows, blur']], color='blue', size=29))
beat(p, '''Sending several rays per pixel, and averaging them, removes aliasing. Distributed ray tracing spreads rays slightly, to get soft shadows, blurry motion and depth of field, like a real camera.''',
     T(8, 'Several rays per pixel -> anti-aliasing;  distributed ray tracing -> soft shadows, motion blur', size=30, color='green'),
     Stamp(1500, L(10), '5 MARKS', rot=-6))

# ===================================================================================== CH 38: REVISION
p = chapter(38, 'Chapter thirty-eight. Revision, and the most asked exam questions.')

p = page('All Formulas: Units 1 to 3', 38)
beat(p, '''Here's every important formula from units one, two and three on one page. Pause and take a photo, or use the notes P D F.''',
     Tab(180, 236, [520, 1040], 52, [['Topic', 'Formula'], ['Frame buffer size', 'width × height × bits per pixel / 8 bytes;  colours = 2ⁿ'],
         ['DDA', 'steps = max(|Δx|, |Δy|);  xinc = Δx/steps,  yinc = Δy/steps'], ['Bresenham (0 < m < 1)', 'p₀ = 2Δy - Δx;  p < 0: p += 2Δy;  else y++, p += 2Δy - 2Δx'],
         ['Midpoint circle', 'p₀ = 1 - r;  p < 0: p += 2x + 1;  else y--, p += 2x + 1 - 2y'], ['Midpoint ellipse', 'p1₀ = ry² - rx²ry + rx²/4;  switch when 2ry²x ≥ 2rx²y'],
         ['Inside-outside', 'odd-even: odd crossings = inside;  winding ≠ 0 = inside'], ['Rotation', "x' = x cos θ - y sin θ,  y' = x sin θ + y cos θ"],
         ['Pivot / fixed point', 'T(p) · R or S · T(-p)'], ['Window to viewport', 'xv = xvmin + (xw - xwmin) · sₓ,  sₓ = Δxv / Δxw'],
         ['Cohen-Sutherland', 'codes TBRL; both 0000 accept; AND ≠ 0 reject'], ['Liang-Barsky', 'p = -Δx, Δx, -Δy, Δy;  u₁ = max(0, q/p<0), u₂ = min(1, q/p>0)']],
         color='blue', size=27))

p = page('All Formulas: Units 4 to 6', 38)
beat(p, '''And units four, five and six.''',
     Tab(180, 236, [520, 1040], 52, [['Topic', 'Formula'], ['Plane', 'Ax + By + Cz + D = 0;  N = (P₂ - P₁) × (P₃ - P₁)'],
         ['Perspective', 'xₚ = x·d/z,  yₚ = y·d/z'], ['Oblique', 'xₚ = x + z L₁ cos φ  (cavalier L₁ = 1, cabinet ½)'],
         ['Bezier', 'BEZₖ,ₙ = C(n, k) uᵏ (1 - u)ⁿ⁻ᵏ;  cubic: (1-u)³, 3u(1-u)², 3u²(1-u), u³'], ['Uniform cubic B-spline', 'start = (P₀ + 4P₁ + P₂) / 6'],
         ['Illumination', 'I = kₐIₐ + k_d I_l cos θ + kₛ I_l cosⁿ φ'], ['Halftone', 'n × n grid -> n² + 1 levels'],
         ['Chromaticity', 'x = X/(X+Y+Z),  y = Y/(X+Y+Z)'], ['YIQ / CMY', 'Y = 0.299R + 0.587G + 0.114B;  C = 1 - R'],
         ['HSV / HLS', 'V = max, S = (max-min)/max;  L = (max+min)/2'], ['Fractal dimension', 'D = log N / log(1/s);  Koch = 1.2619'],
         ['Ray-sphere', 't² + bt + c = 0,  b = 2d·(O-C),  c = |O-C|² - r²']], color='blue', size=27))

p = page('Most Asked Exam Questions', 38)
QS = [('Unit 1', 'Raster vs random scan · CRT working · frame buffer size numericals · input devices · GKS, PHIGS, OpenGL'),
      ('Unit 2', 'DDA and Bresenham numericals · midpoint circle / ellipse · scan-line fill · odd-even vs winding · boundary vs flood fill'),
      ('Unit 3', 'Composite transforms (pivot, fixed point) · reflection · window to viewport · Cohen-Sutherland · Liang-Barsky · S-H'),
      ('Unit 4', 'Polygon tables · plane equation · Bezier numerical + properties · Bezier vs B-spline · 3D rotation · projections'),
      ('Unit 5', 'Phong model numerical · halftone and dithering · chromaticity diagram · RGB, CMY, YIQ, HSV, HLS conversions'),
      ('Unit 6', 'Animation stages · key frames · tweening and morphing · Koch curve and fractal dimension · L-systems · ray tracing')]
beat(p, '''Now the most asked questions, unit by unit. Unit one: raster versus random scan, the C R T, frame buffer numericals, input devices, and the standards. Unit two: D D A and Bresenham, the midpoint circle and ellipse, scan-line fill, inside-outside tests, and boundary versus flood fill.
Unit three: composite transformations about a point, reflections, window to viewport, Cohen-Sutherland, Liang-Barsky, and Sutherland-Hodgman.''',
     *[x for i, (u, q) in enumerate(QS[:3]) for x in (T(2 * i, u, size=34, font='bold', color='red'), T(2 * i + 1, q, x=220, size=27, color='blue'))])
beat(p, '''Unit four: polygon tables, the plane equation, Bezier numericals and properties, Bezier versus B-spline, 3D rotation, and projections. Unit five: the Phong model numerical, halftoning and dithering, the chromaticity diagram, and colour model conversions. Unit six: animation stages, key frames, tweening and morphing, the Koch curve and fractal dimension, L-systems, and ray tracing.''',
     *[x for i, (u, q) in enumerate(QS[3:]) for x in (T(6 + 2 * i, u, size=34, font='bold', color='red'), T(7 + 2 * i, q, x=220, size=27, color='blue'))],
     Stamp(1550, L(13), 'REVISE THESE', rot=-6))

p = page('How to Write Answers for Full Marks', 38)
beat(p, '''How to write answers for full marks. One: start with the definition, in one or two lines. Two: write the formula or the algorithm. Three: solve the numerical step by step, with a table of every step, exactly like in this video.''',
     *[T(i, s, x=200, size=34, color='blue') for i, s in enumerate([
         '1. Start with the [h:definition] (1 to 2 lines)', '2. Write the [h:formula / algorithm]', '3. Solve step by step with a [h:table of every step]'])])
beat(p, '''Four: draw a neat diagram: the pixel grid, the window and the clipped line, the curve with its control points. Five: box the final answer. And six: mention advantages and disadvantages, or compare with the related method.
Practise each numerical from this video once on paper, and you'll be ready.''',
     *[T(3 + i, s, x=200, size=34, color='blue') for i, s in enumerate([
         '4. Draw a neat [h:diagram] (pixel grid, window, control points)', '5. [h:Box] the final answer', '6. Add pros / cons or a comparison table'])],
     T(8, 'Practise every numerical from this video once on paper!', size=36, color='green'),
     Stamp(1500, L(10), 'ALL THE BEST', color='green', rot=-6, size=40))

# ===================================================================================== OUTRO
p = page('All the Best!', 0, kind='outro')
beat(p, '''That's the complete Computer Graphics and Multimedia syllabus, all six units: display systems, scan conversion and filling, 2D transformations and clipping,
3D curves, surfaces and projections, illumination and colour models, and animation, fractals and ray tracing.''')
beat(p, '''The handwritten notes from this video are in a free P D F; the link is in the description. If this helped you, share it with friends who have the exam, and subscribe to TechVibe24.
Comment below which subject you want next. All the best for your exams!''')
