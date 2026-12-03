# ===================================================================================== CH 15: 2D TRANSFORMATIONS
p = chapter(15, 'Unit three. Chapter fifteen. Two-dimensional transformations.')
def tri_draw(f, pts, color='blue', labels=None, w=4):
    out = [Poly([f(*q) for q in pts + [pts[0]]], color, w)]
    if labels: out += [T(0, f'{n}{q}'.replace(' ', ''), x=f(*q)[0] + 8, y=f(*q)[1] - 8, size=24, color=color) for n, q in zip(labels, pts)]
    return out

p = page('Basic 2D Transformations', 15)
fT = mapper(1260, 760, 46)
beat(p, '''A transformation changes the position, size or orientation of an object. The three basic ones are translation, rotation and scaling.
Translation moves an object without changing its shape: add t x to every x, and t y to every y.''',
     T(0, '[h:Translation]:  x\' = x + tₓ,   y\' = y + tᵧ', size=36, color='black'),
     *Axes(fT, (-1, 11), (-1, 9), size=20, step=2), *tri_draw(fT, TRI, 'blue'), *tri_draw(fT, apply2(T2(3, 1), TRI), 'green'),
     T(0, 'ABC', x=fT(3.2, 3)[0], y=fT(3.2, 3)[1], size=26, color='blue'), T(0, "A'B'C'", x=fT(6.4, 4)[0], y=fT(6.4, 4)[1], size=26, color='green'))
beat(p, '''Example: move the triangle A two, two; B six, two; C four, five by t x equals three and t y equals one. The new triangle is five, three; nine, three; and seven, six.''',
     T(1, 'A(2, 2), B(6, 2), C(4, 5),  tₓ = 3, tᵧ = 1  ->  A\'(5, 3), B\'(9, 3), C\'(7, 6)', size=31, color='blue'))
beat(p, '''Rotation turns an object about the origin by an angle theta. Anticlockwise is positive. The new x is x cos theta minus y sin theta, and the new y is x sin theta plus y cos theta.
Example: rotate the point four, three by forty-five degrees. x dash is four times zero point seven zero seven minus three times zero point seven zero seven, which is zero point seven one. y dash is four times zero point seven zero seven plus three times zero point seven zero seven, which is four point nine five.''',
     T(3, '[h:Rotation] (about origin, anticlockwise +):', size=34, color='black'),
     T(4, 'x\' = x cos θ - y sin θ,    y\' = x sin θ + y cos θ', x=220, size=34, color='black'),
     T(5, '(4, 3), θ = 45°:  x\' = (4 - 3)(0.707) = 0.71,  y\' = (4 + 3)(0.707) = 4.95', x=220, size=28))
beat(p, '''Scaling changes the size: multiply x by s x and y by s y. Values more than one enlarge, less than one shrink. If s x equals s y, it's uniform scaling, and the shape is kept. Note that scaling about the origin also moves the object toward or away from the origin.''',
     T(7, '[h:Scaling]:  x\' = x · sₓ,   y\' = y · sᵧ    (sₓ = sᵧ: uniform)', size=34, color='black'),
     T(8, '> 1 enlarge,  < 1 shrink;  scaling about the origin also [r:moves] the object', x=220, size=28))

p = page('Homogeneous Coordinates', 15)
beat(p, '''Translation is an addition, but rotation and scaling are multiplications. To combine them easily, we want every transformation to be a matrix multiplication. The trick is homogeneous coordinates: write the point x, y as a three-element column, x, y, one.''',
     T(0, 'Point (x, y)  ->  [h:(x, y, 1)]  : now every transformation is a 3 × 3 matrix product', size=34, color='black'))
beat(p, '''Here are the three matrices. Translation: one, zero, t x; zero, one, t y; zero, zero, one. Rotation: cos theta, minus sin theta, zero; sin theta, cos theta, zero; zero, zero, one. Scaling: s x, zero, zero; zero, s y, zero; zero, zero, one.
The new point is the matrix times the column x, y, one.''',
     T(2, 'Translation T', x=200, size=32, color='red'), *Mat(200, L(3) - 10, [['1', '0', 'tₓ'], ['0', '1', 'tᵧ'], ['0', '0', '1']], cw=90, rh=54, size=32),
     T(2, 'Rotation R(θ)', x=700, size=32, color='red'), *Mat(700, L(3) - 10, [['cos θ', '-sin θ', '0'], ['sin θ', 'cos θ', '0'], ['0', '0', '1']], cw=130, rh=54, size=30),
     T(2, 'Scaling S', x=1300, size=32, color='red'), *Mat(1300, L(3) - 10, [['sₓ', '0', '0'], ['0', 'sᵧ', '0'], ['0', '0', '1']], cw=90, rh=54, size=32),
     T(7, '[x\'  y\'  1]ᵀ = M · [x  y  1]ᵀ', size=38, color='black'))
beat(p, '''Example: rotate the triangle A, B, C by ninety degrees about the origin. Cos ninety is zero, and sin ninety is one. So x dash is minus y, and y dash is x. A two, two becomes minus two, two. B six, two becomes minus two, six. C four, five becomes minus five, four.''',
     T(9, 'θ = 90°:  x\' = -y,  y\' = x', size=34, color='red'),
     T(10, 'A(2, 2) -> (-2, 2),   B(6, 2) -> (-2, 6),   C(4, 5) -> (-5, 4)', x=220, size=33, color='black'))

# ===================================================================================== CH 16: COMPOSITE
p = chapter(16)

p = page('Composite Transformations', 16)
beat(p, '''A composite transformation is a sequence of transformations. With matrices, we just multiply them into one matrix, and apply that once to every point. That's much faster for objects with thousands of points.
If we apply M one first, then M two, then M three, the composite is M three times M two times M one. The first one applied is on the right.''',
     T(0, 'Apply M₁, then M₂, then M₃   ->   [h:M = M₃ · M₂ · M₁]   (first applied is on the right)', size=33, color='black'))
beat(p, '''Some useful facts. Two translations add: t one plus t two. Two rotations add their angles. Two scalings multiply their factors.
But in general, matrix multiplication is not commutative. Rotating and then translating gives a different result from translating and then rotating. So the order matters.''',
     *Bul(2, 'T(t₁) · T(t₂) = T(t₁ + t₂)    R(θ₁) · R(θ₂) = R(θ₁ + θ₂)    S(s₁) · S(s₂) = S(s₁ · s₂)', size=31),
     *Bul(3, 'In general  M₁ · M₂ ≠ M₂ · M₁   ->   [r:order matters]', size=32))

p = page('Rotation about a Pivot Point', 16)
fP = mapper(1250, 700, 50)
Mp = mm(T2(2, 2), mm(R2(90), T2(-2, -2))); rp = apply2(Mp, TRI)
beat(p, '''The rotation matrix turns objects about the origin. To rotate about any pivot point x r, y r, use three steps. One: translate so that the pivot moves to the origin. Two: rotate. Three: translate back.
So the composite is T of x r, y r, times R of theta, times T of minus x r, minus y r.''',
     T(0, 'Rotate about pivot (xᵣ, yᵣ):  1. T(-xᵣ, -yᵣ)   2. R(θ)   3. T(xᵣ, yᵣ)', size=33, color='black'),
     T(1, '[h:M = T(xᵣ, yᵣ) · R(θ) · T(-xᵣ, -yᵣ)]', x=220, size=36, color='black'))
beat(p, f'''Example: rotate the triangle by ninety degrees about its own vertex A, two, two. Multiplying the three matrices gives zero, minus one, four; one, zero, zero; zero, zero, one.
Apply it: A stays at two, two, of course. B six, two becomes two, six. C four, five becomes minus one, four.''',
     *Mat(220, L(3), [[fmt(v) for v in r] for r in [[0, -1, 4], [1, 0, 0], [0, 0, 1]]], cw=80, rh=54, size=32),
     T(0, 'M =', x=150, y=L(4) + 14, size=32, color='black'),
     T(7, f'A(2, 2) -> {rp[0]},   B(6, 2) -> {rp[1]},   C(4, 5) -> {rp[2]}'.replace('.0', ''), size=31, color='black'),
     *Axes(fP, (-3, 8), (-1, 7), size=20, step=2), *tri_draw(fP, TRI, 'blue'), *tri_draw(fP, rp, 'green'),
     Ell(fP(2, 2)[0] - 9, fP(2, 2)[1] - 9, 18, 18, None, 'red', fill='pink'), T(0, 'pivot A', x=fP(2, 2)[0] + 14, y=fP(2, 2)[1] + 30, size=24, color='red'))

p = page('Scaling about a Fixed Point', 16)
fS = mapper(1250, 760, 50)
Ms = mm(T2(2, 2), mm(S2(2, 2), T2(-2, -2))); rs = apply2(Ms, TRI)
beat(p, '''Scaling about the origin also moves the object. To scale about a fixed point x f, y f, which should stay in place, use the same three steps: translate the fixed point to the origin, scale, translate back.
The composite matrix is s x, zero, x f times one minus s x; zero, s y, y f times one minus s y; zero, zero, one.''',
     T(0, '[h:M = T(x_f, y_f) · S(sₓ, sᵧ) · T(-x_f, -y_f)]', size=36, color='black'),
     *Mat(220, L(1) + 10, [['sₓ', '0', 'x_f (1 - sₓ)'], ['0', 'sᵧ', 'y_f (1 - sᵧ)'], ['0', '0', '1']], cw=150, rh=54, size=30))
beat(p, f'''Example: double the triangle's size about A, two, two. s x and s y are two, and x f times one minus two is minus two. A stays at two, two. B six, two becomes ten, two. C four, five becomes six, eight. The triangle doubled, and A didn't move.''',
     T(6, 'sₓ = sᵧ = 2 about A(2, 2):  M = [2 0 -2; 0 2 -2; 0 0 1]', size=32, color='red'),
     T(7, f'A -> {rs[0]},  B -> {rs[1]},  C -> {rs[2]}', size=33, color='black'),
     *Axes(fS, (-1, 11), (-1, 9), size=20, step=2), *tri_draw(fS, TRI, 'blue'), *tri_draw(fS, rs, 'green'))
beat(p, '''The same idea works for any transformation about any point: move the special point to the origin, do the simple transformation, and move back. Remember this three-step pattern; it appears everywhere, in 2D and 3D.''',
     T(11, 'Pattern: [h:move to origin -> transform -> move back]', size=34, color='green'),
     Stamp(300, L(13), 'MOST ASKED', rot=-6))

# ===================================================================================== CH 17: REFLECTION & SHEARING
p = chapter(17)

p = page('Reflection', 17)
RF = list(REFL.items())
beat(p, '''Reflection gives a mirror image of the object. There are five standard reflections. About the x-axis, y changes sign. About the y-axis, x changes sign. About the origin, both change sign. About the line y equals x, x and y swap. About y equals minus x, they swap and both change sign.''',
     Tab(180, 236, [230, 380, 360, 640], 56, [['About', 'Rule', 'Matrix (2 × 2 part)', 'Triangle A(2,2) B(6,2) C(4,5) becomes']] +
         [[k, r, m, ', '.join(f'({int(a)}, {int(b)})' for a, b in apply2(M, TRI))] for (k, M), r, m in zip(RF,
             ["(x, -y)", "(-x, y)", "(-x, -y)", "(y, x)", "(-y, -x)"],
             ['[1 0; 0 -1]', '[-1 0; 0 1]', '[-1 0; 0 -1]', '[0 1; 1 0]', '[0 -1; -1 0]'])], color='blue', size=29))
fR = mapper(1450, 880, 30)
beat(p, '''For example, reflecting about y equals x swaps the coordinates: A stays at two, two, B becomes two, six, and C becomes five, four. Notice that a reflection about the origin is the same as a rotation by one hundred and eighty degrees.''',
     *Axes(fR, (-7, 8), (-1, 7.5), ticks=False), Ln([fR(-1, -1), fR(7, 7)], 'grey', 2), T(0, 'y = x', x=fR(6.4, 7)[0] - 80, y=fR(6.4, 7)[1], size=24, color='grey'),
     *tri_draw(fR, TRI, 'blue'), *tri_draw(fR, apply2(REFL['y = x'], TRI), 'green'), *tri_draw(fR, apply2(REFL['y-axis'], TRI), 'red'),
     T(9, 'reflection about the origin = rotation by 180°', size=32, color='black'),
     T(10, 'green: about y = x      red: about the y-axis', size=28, color='grey'))
beat(p, '''To reflect about any line y equals m x plus c: translate the line to pass through the origin, rotate it onto the x-axis, reflect about the x-axis, then rotate back and translate back.''',
     T(12, 'About y = mx + c:  T(0, -c) -> R(-θ) -> reflect in x-axis', size=28, color='black'),
     T(13, '-> R(θ) -> T(0, c),   θ = tan⁻¹ m', x=440, size=28, color='black'))

p = page('Shearing', 17)
SQ = [(0, 0), (1, 0), (1, 1), (0, 1)]
fH = mapper(300, 800, 110); fH2 = mapper(1000, 800, 110)
beat(p, '''Shearing slants an object, like pushing the top of a deck of cards sideways. An x-direction shear moves each point sideways in proportion to its height: x dash equals x plus s h x times y, and y stays the same.''',
     T(0, '[h:x-shear]:  x\' = x + shₓ · y,   y\' = y        matrix [1 shₓ 0; 0 1 0; 0 0 1]', size=32, color='black'))
beat(p, f'''Example: the unit square zero, zero; one, zero; one, one; zero, one, with s h x equal to two. The bottom points stay, because y is zero. The top points move right by two: one, one becomes three, one, and zero, one becomes two, one. The square becomes a slanted parallelogram.''',
     T(1, 'unit square, shₓ = 2:  (1, 1) -> (3, 1),  (0, 1) -> (2, 1)', x=220, size=31),
     *Axes(fH, (-.3, 3.5), (-.3, 3.6), ticks=False), Poly([fH(*q) for q in SQ + [SQ[0]]], 'blue', 4),
     Poly([fH(*q) for q in apply2(SHX(2), SQ) + [apply2(SHX(2), SQ)[0]]], 'green', 4), T(0, 'x-shear', x=fH(1, 1.3)[0], y=fH(1, 1.3)[1], size=28, color='green'))
beat(p, f'''A y-direction shear moves points up in proportion to x: y dash equals y plus s h y times x. With s h y equal to two, one, zero becomes one, two, and one, one becomes one, three.''',
     T(3, '[h:y-shear]:  x\' = x,   y\' = y + shᵧ · x        shᵧ = 2:  (1, 0) -> (1, 2),  (1, 1) -> (1, 3)', size=31, color='black'),
     *Axes(fH2, (-.3, 3.5), (-.3, 3.6), ticks=False), Poly([fH2(*q) for q in SQ + [SQ[0]]], 'blue', 4),
     Poly([fH2(*q) for q in apply2(SHY(2), SQ) + [apply2(SHY(2), SQ)[0]]], 'green', 4), T(0, 'y-shear', x=fH2(1.3, 2.4)[0], y=fH2(1.3, 2.4)[1], size=28, color='green'))

# ===================================================================================== CH 18: WINDOW TO VIEWPORT
p = chapter(18, 'Chapter eighteen. The viewing pipeline, and window to viewport transformation.')

p = page('The 2D Viewing Pipeline', 18)
beat(p, '''In viewing, we choose which part of the picture to show, and where on the screen. The window is a rectangle in world coordinates: what we want to see. The viewport is a rectangle on the screen: where we want to show it.
Window means what to see. Viewport means where to see it.''',
     T(0, '[h:Window]: area of the world we want to see  ("what")', size=34, color='black'),
     T(1, '[h:Viewport]: area on the screen where it is shown  ("where")', size=34, color='black'))
beat(p, '''The 2D viewing pipeline: build each object in modelling coordinates, place it in world coordinates, convert to viewing coordinates using the window, normalise to the range zero to one, then map to device coordinates, the actual pixels. Clipping removes everything outside the window.''',
     *Flow(180, 430, ['Modelling coords', 'World coords', 'Viewing coords', 'Normalised (0-1)', 'Device coords'], w=270, h=90, gap=50, size=24, fill='sky'),
     T(8, 'Clipping (against the window) removes parts outside the view', size=32, color='red'))
beat(p, '''Zooming is easy with this idea. Make the window smaller, and the same viewport shows a smaller area larger: zoom in. Make the window bigger: zoom out. Moving the window across the world is panning.''',
     T(10, 'smaller window -> [h:zoom in]   ·   bigger window -> zoom out   ·   moving the window -> [h:panning]', size=31, color='green'))

p = page('Window-to-Viewport Mapping', 18)
sx, sy, xv, yv = win2view(*WPT, WIN, VIEW)
beat(p, '''A point x w, y w in the window must go to the same relative position in the viewport. If it's one quarter of the way across the window, it should be one quarter of the way across the viewport.
So x v equals x v min plus x w minus x w min, times s x, where s x is the viewport width over the window width. Same for y.''',
     T(0, '(xv - xvmin) / (xvmax - xvmin) = (xw - xwmin) / (xwmax - xwmin)    (same relative position)', size=30, color='blue'),
     T(1, '[h:xv = xvmin + (xw - xwmin) · sₓ],   sₓ = (xvmax - xvmin) / (xwmax - xwmin)', size=34, color='black'),
     T(2, '[h:yv = yvmin + (yw - ywmin) · sᵧ],   sᵧ = (yvmax - yvmin) / (ywmax - ywmin)', size=34, color='black'))
beat(p, f'''Example: the window goes from twenty to eighty in x and forty to eighty in y. The viewport goes from thirty to sixty in x and forty to sixty in y. Map the point thirty, eighty.
s x is thirty over sixty, zero point five. s y is twenty over forty, zero point five. x v is thirty plus ten times zero point five, thirty-five. y v is forty plus forty times zero point five, sixty. So the point maps to thirty-five, sixty.''',
     T(4, 'Window (20, 40)-(80, 80),  viewport (30, 40)-(60, 60),  point (30, 80)', size=32, color='red'),
     T(5, f'sₓ = 30/60 = {sx},  sᵧ = 20/40 = {sy}', x=220, size=32),
     T(6, f'xv = 30 + (30 - 20)(0.5) = {xv:g},   yv = 40 + (80 - 40)(0.5) = {yv:g}   ->   [h:({xv:g}, {yv:g})]', x=220, size=32, color='black'),
     Box(300, 650, 360, 240, None, 'blue'), T(0, 'window', x=420, y=640, size=26, color='blue'), Ell(300 + 60 - 9, 650 - 9, 18, 18, None, 'red', fill='pink'),
     T(0, '(30, 80)', x=370, y=690, size=24, color='red'),
     Box(1000, 740, 240, 160, None, 'green'), T(0, 'viewport', x=1100, y=730, size=26, color='green'), Ell(1000 + 40 - 9, 740 - 9, 18, 18, None, 'red', fill='pink'),
     T(0, '(35, 60)', x=1050, y=780, size=24, color='red'), Arr(680, 760, 980, 800, 'black', 'mapping', ly=-16))
beat(p, '''As a composite, this is: translate the window corner to the origin, scale by s x and s y, then translate to the viewport corner. If s x and s y are different, the picture gets stretched. To avoid distortion, keep the same aspect ratio for the window and viewport.''',
     T(14, 'M = T(xvmin, yvmin) · S(sₓ, sᵧ) · T(-xwmin, -ywmin);   sₓ ≠ sᵧ -> picture [r:stretched]', size=29, color='black'))

# ===================================================================================== CH 19: COHEN-SUTHERLAND
p = chapter(19)

p = page('Clipping and Region Codes', 19)
beat(p, '''Clipping removes the parts of a picture that lie outside the window. The simplest is point clipping: keep a point only if x is between x min and x max, and y is between y min and y max.
For the window ten, ten to eighty, sixty: the point thirty, twenty is kept. The point fifty, seventy is removed, because seventy is more than sixty.''',
     T(0, '[h:Point clipping]: keep (x, y) if  xmin ≤ x ≤ xmax  and  ymin ≤ y ≤ ymax', size=33, color='black'),
     T(1, 'window (10, 10)-(80, 60):  (30, 20) kept;  (50, 70) [r:removed] (70 > 60)', x=220, size=31))
RC = [['1001', '1000', '1010'], ['0001', '0000', '0010'], ['0101', '0100', '0110']]
beat(p, '''Cohen-Sutherland line clipping divides the plane into nine regions around the window. Each region gets a four-bit code, read as top, bottom, right, left. A bit is one if the point is beyond that edge.
The window itself is zero, zero, zero, zero. Above the window is one, zero, zero, zero. Left of it is zero, zero, zero, one. Top-left corner is one, zero, zero, one.''',
     Tab(1000, L(3), [180, 180, 180], 90, RC, color='blue', size=34, hdr=False, fills={(1, 1): 'green'}),
     T(0, 'bits: [h:T B R L]', x=1000, y=L(3) - 20, size=30, color='black'),
     *Bul(3, 'bit 1 (L): x < xmin', size=31), *Bul(4, 'bit 2 (R): x > xmax', size=31), *Bul(5, 'bit 3 (B): y < ymin', size=31), *Bul(6, 'bit 4 (T): y > ymax', size=31))
beat(p, '''Now the rules for a line with end codes C one and C two. If both codes are zero, the line is fully inside: accept it. If C one AND C two, the bitwise AND, is not zero, both ends are outside the same edge: reject it.
Otherwise, take an end that's outside, find where the line crosses the edge given by one of its one bits, replace that end with the crossing point, and repeat.''',
     T(9, '1. C₁ = C₂ = 0000  ->  [g:accept] (fully inside)', size=33, color='black'),
     T(10, '2. C₁ AND C₂ ≠ 0000  ->  [r:reject] (both beyond the same edge)', size=33, color='black'),
     T(11, '3. else clip an outside end at an edge where its bit is 1, and repeat', size=33, color='black'),
     T(12, 'vertical edge x = xₑ:  y = y₁ + m (xₑ - x₁)      horizontal edge y = yₑ:  x = x₁ + (yₑ - y₁) / m', size=29, color='blue'))

p = page('Cohen-Sutherland: Worked Example', 19)
fC = mapper(1120, 900, 7)
cs3 = cohen_sutherland(*CS_LINES[2], CSW); cs4 = cohen_sutherland(*CS_LINES[3], CSW)
beat(p, '''Window: ten, ten to eighty, sixty. Line one from twenty, twenty to fifty, forty: both codes are zero, zero, zero, zero, so accept.
Line two from zero, seventy to thirty, ninety: codes one, zero, zero, one and one, zero, zero, zero. Their AND is one, zero, zero, zero, not zero: both are above the window. Reject.''',
     Box(*fC(10, 60), 70 * 7, 50 * 7, None, 'black'), T(0, 'window (10, 10)-(80, 60)', x=fC(10, 60)[0], y=fC(10, 60)[1] - 12, size=24, color='black'),
     Ln([fC(20, 20), fC(50, 40)], 'green', 5), Ln([fC(0, 70), fC(30, 90)], 'red', 4),
     T(0, 'Line 1: (20, 20)-(50, 40): 0000, 0000 -> [g:accept]', x=180, y=L(0), size=30, color='black'),
     T(0, 'Line 2: (0, 70)-(30, 90): 1001 AND 1000 = 1000 -> [r:reject]', x=180, y=L(1), size=30, color='black'))
(a3, b3) = cs3[0], cs3[1]
beat(p, f'''Line three from five, twenty to ninety, fifty. Codes: zero, zero, zero, one, left, and zero, zero, one, zero, right. The AND is zero, so we must clip. The slope is thirty over eighty-five, zero point three five three.
P one is left of the window: clip at x equals ten. y is twenty plus zero point three five three times five, which is twenty-one point seven six. P two is right: clip at x equals eighty. y is twenty plus zero point three five three times seventy-five, forty-six point four seven. Both new codes are zero. Accept from ten, twenty-one point seven six to eighty, forty-six point four seven.''',
     Ln([fC(5, 20), fC(90, 50)], 'grey', 3), Ln([fC(*a3), fC(*b3)], 'green', 6),
     T(0, 'Line 3: (5, 20)-(90, 50): 0001, 0010, AND = 0000 -> clip', x=180, y=L(3), size=30, color='black'),
     T(0, 'm = 30 / 85 = 0.353', x=220, y=L(4), size=30),
     T(0, f'P1 (left, x = 10): y = 20 + 0.353(5) = {a3[1]:.2f}', x=220, y=L(5), size=30),
     T(0, f'P2 (right, x = 80): y = 20 + 0.353(75) = {b3[1]:.2f}', x=220, y=L(6), size=30),
     T(0, f'[h:clipped: (10, {a3[1]:.2f}) to (80, {b3[1]:.2f})]', x=220, y=L(7), size=30, color='black'))
beat(p, f'''Line four from forty, zero to a hundred, thirty: codes zero, one, zero, zero, below, and zero, zero, one, zero, right. Clip P one at the bottom edge, y equals ten: x is forty plus ten over zero point five, which is sixty. Clip P two at the right edge, x equals eighty: y is twenty. Result: sixty, ten to eighty, twenty.''',
     Ln([fC(40, 0), fC(100, 30)], 'grey', 3), Ln([fC(*cs4[0]), fC(*cs4[1])], 'green', 6),
     T(0, 'Line 4: (40, 0)-(100, 30): 0100, 0010, m = 0.5', x=180, y=L(9), size=30, color='black'),
     T(0, 'bottom y = 10: x = 40 + 10/0.5 = 60;  right x = 80: y = 20', x=220, y=L(10), size=30),
     T(0, '[h:clipped: (60, 10) to (80, 20)]', x=220, y=L(11), size=30, color='black'))

# ===================================================================================== CH 20: LIANG-BARSKY
p = chapter(20)

p = page('Liang-Barsky: The Idea', 20)
beat(p, '''Liang-Barsky clipping uses the parametric form of the line. x equals x one plus u times delta x, and y equals y one plus u times delta y, where u goes from zero at the first end to one at the second end.
A point is inside the window when x min is at most x, which is at most x max, and the same for y. These four conditions can all be written as u times p k is at most q k.''',
     T(0, 'x = x₁ + u·Δx,   y = y₁ + u·Δy,   0 ≤ u ≤ 1', size=38, color='black'),
     T(1, 'inside: xmin ≤ x₁ + uΔx ≤ xmax,  ymin ≤ y₁ + uΔy ≤ ymax   ->   [h:u · pₖ ≤ qₖ]', size=32, color='black'),
     Tab(180, L(2) + 10, [220, 260, 320], 54, [['Edge', 'pₖ', 'qₖ'], ['left (k=1)', '-Δx', 'x₁ - xmin'], ['right (k=2)', 'Δx', 'xmax - x₁'],
                                             ['bottom (k=3)', '-Δy', 'y₁ - ymin'], ['top (k=4)', 'Δy', 'ymax - y₁']], color='blue', size=30))
beat(p, '''The rules. If p k is zero, the line is parallel to that edge; if q k is also negative, the line is outside: reject. If p k is negative, the line enters the window across that edge: u one is the maximum of zero and all such q over p. If p k is positive, the line leaves: u two is the minimum of one and all such q over p.
If u one is greater than u two, reject. Otherwise, the visible part goes from u one to u two.''',
     T(0, 'pₖ = 0 and qₖ < 0  ->  [r:reject] (parallel, outside)', x=1000, y=L(3), size=28, color='black'),
     T(0, 'pₖ < 0 (entering):  [h:u₁ = max(0, qₖ/pₖ)]', x=1000, y=L(4), size=28, color='black'),
     T(0, 'pₖ > 0 (leaving):   [h:u₂ = min(1, qₖ/pₖ)]', x=1000, y=L(5), size=28, color='black'),
     T(0, 'u₁ > u₂  ->  [r:reject];  else clip from u₁ to u₂', x=1000, y=L(6), size=28, color='black'))

p = page('Liang-Barsky: Worked Example', 20)
lbrows, (u1, u2, A_, B_) = liang_barsky(*LB_LINE, LBW)
fL = mapper(1150, 900, 6.5)
beat(p, '''Example: clip the line from zero, twenty to ninety, fifty against the window ten, ten to eighty, sixty. Delta x is ninety, delta y is thirty.''',
     T(0, '(0, 20) to (90, 50),  window (10, 10)-(80, 60):  Δx = 90,  Δy = 30', size=33, color='black'),
     Box(*fL(10, 60), 70 * 6.5, 50 * 6.5, None, 'black'), Ln([fL(0, 20), fL(90, 50)], 'grey', 3))
beat(p, '''Left: p is minus ninety, q is zero minus ten, minus ten, and q over p is one ninth. Negative p, so entering. Right: p is ninety, q is eighty, ratio eight ninths, leaving. Bottom: p is minus thirty, q is ten, ratio minus one third, entering. Top: p is thirty, q is forty, ratio four thirds, leaving.''',
     Tab(180, L(1) + 10, [170, 120, 120, 160, 200], 54, [['Edge', 'p', 'q', 'q / p', 'type']] +
         [[nm, p_, q_, str(r_) if r_ is not None else '-', 'entering' if p_ < 0 else 'leaving'] for nm, p_, q_, r_ in lbrows], color='blue', size=30,
         colors={(1, 3): 'red', (2, 3): 'green'}))
beat(p, f'''u one is the maximum of zero, one ninth and minus one third: one ninth. u two is the minimum of one, eight ninths and four thirds: eight ninths. u one is less than u two, so part of the line is visible.
At u one ninth: x is ninety over nine, ten, and y is twenty plus thirty over nine, twenty-three point three three. At u eight ninths: x is eighty, and y is twenty plus eighty over three, forty-six point six seven.''',
     T(7, 'u₁ = max(0, 1/9, -1/3) = [h:1/9]      u₂ = min(1, 8/9, 4/3) = [h:8/9]', size=33, color='black'),
     T(8, f'u₁: (0 + 90/9, 20 + 30/9) = (10, {float(A_[1]):.2f})', x=220, size=32),
     T(9, f'u₂: (0 + 80, 20 + 240/9) = (80, {float(B_[1]):.2f})', x=220, size=32),
     Ln([fL(float(A_[0]), float(A_[1])), fL(float(B_[0]), float(B_[1]))], 'green', 6))
beat(p, '''Liang-Barsky is usually faster than Cohen-Sutherland, because it decides everything from the four p and q values, and calculates the intersection points only once, at the end. Cohen-Sutherland may compute several intersections that later get clipped again.''',
     T(13, 'Faster than Cohen-Sutherland: intersections computed [h:only once], fewer divisions', size=30, color='green'),
     Stamp(300, L(11), '10 MARKS', rot=-6))

# ===================================================================================== CH 21: NLN + POLYGON CLIPPING
p = chapter(21, 'Chapter twenty-one. Nicholl-Lee-Nicholl clipping, and polygon clipping.')

p = page('Nicholl-Lee-Nicholl (NLN)', 21)
fN = mapper(1100, 860, 6)
corners = [(10, 60), (80, 60), (80, 10), (10, 10)]; P1N = (0, 30)
beat(p, '''The Nicholl-Lee-Nicholl algorithm, or N L N, avoids the repeated clipping of Cohen-Sutherland. It first finds which of three places P one is in: inside the window, in an edge region, or in a corner region. The other cases are the same by symmetry.''',
     T(0, 'NLN: find where P1 is: [h:inside], in an [h:edge region], or in a [h:corner region] (others by symmetry)', size=31, color='black'),
     Box(*fN(10, 60), 70 * 6, 50 * 6, None, 'black'))
beat(p, '''Say P one is in the left edge region. Draw four lines from P one through the four window corners. These split the plane into regions: L T, the line crosses left then top; L R, left then right; L B, left then bottom; and L, the line ends inside after crossing left.
We find P two's region by comparing slopes, then compute only the intersections that region needs.''',
     *[Ln([fN(*P1N), fN(P1N[0] + (cx_ - P1N[0]) * 1.6, P1N[1] + (cy_ - P1N[1]) * 1.6)], 'grey', 2) for cx_, cy_ in corners],
     Ell(fN(*P1N)[0] - 9, fN(*P1N)[1] - 9, 18, 18, None, 'red', fill='pink'), T(0, 'P1 (0, 30)', x=fN(*P1N)[0] - 150, y=fN(*P1N)[1] + 8, size=24, color='red'),
     T(0, 'LT', x=fN(50, 75)[0], y=fN(50, 75)[1], size=28, color='blue'), T(0, 'LR', x=fN(95, 45)[0], y=fN(95, 45)[1], size=28, color='blue'),
     T(0, 'LB', x=fN(50, 2)[0], y=fN(50, 2)[1], size=28, color='blue'), T(0, 'L', x=fN(40, 32)[0], y=fN(40, 32)[1], size=28, color='blue'))
beat(p, '''Example: window ten, ten to eighty, sixty. P one is zero, thirty, and P two is ninety, fifty. Slopes from P one to the corners: top-right, thirty over eighty, zero point three seven five. Bottom-right, minus twenty over eighty, minus zero point two five.
The slope of P one P two is twenty over ninety, zero point two two. It lies between minus zero point two five and zero point three seven five, so P two is in region L R. Clip at the left edge: ten, thirty-two point two two. And at the right edge: eighty, forty-seven point seven eight. Only two intersections, both needed.''',
     T(2, 'P1 (0, 30), P2 (90, 50):  m(P1P2) = 20/90 = 0.22', size=30, color='black'),
     T(3, 'to top-right corner: 30/80 = 0.375;  to bottom-right: -20/80 = -0.25', size=30),
     T(4, '-0.25 < 0.22 < 0.375  ->  region [h:LR]  ->  clip at left and right only', size=30, color='black'),
     T(5, 'left x = 10: y = 32.22;   right x = 80: y = 47.78', size=30, color='green'),
     Ln([fN(0, 30), fN(90, 50)], 'grey', 2), Ln([fN(10, 32.22), fN(80, 47.78)], 'green', 6))
beat(p, '''N L N does fewer comparisons and divisions than both Cohen-Sutherland and Liang-Barsky, but it has many cases, and it works only in two dimensions.''',
     T(14, 'NLN: fewest operations, but many cases; only for 2D', size=30, color='green'))

p = page('Sutherland-Hodgman Polygon Clipping', 21)
beat(p, '''To clip a polygon, Sutherland-Hodgman clips it against one window edge at a time: left, then right, then bottom, then top. The output polygon of one stage is the input of the next.
For each edge of the polygon, from vertex S to vertex E, there are four cases.''',
     T(0, 'Clip against [h:one window edge at a time]: left -> right -> bottom -> top; output feeds the next stage', size=31, color='black'),
     Tab(180, L(2), [330, 430], 60, [['S -> E', 'Output'], ['in -> in', 'E'], ['in -> out', 'intersection I'], ['out -> out', 'nothing'], ['out -> in', 'I, then E']],
         color='blue', size=32, fills={(1, 1): 'green', (2, 1): 'yellow', (3, 1): 'pink', (4, 1): 'yellow'}))
beat(p, '''In to in: output E. In to out: output only the intersection point. Out to out: output nothing. Out to in: output the intersection, and then E. That's it.''',
     Stamp(1100, L(5), 'LEARN THE 4 CASES', rot=-6))

p = page('Sutherland-Hodgman: Worked Example', 21)
shs = sutherland_hodgman(SH_POLY, SH_W)
fH3 = mapper(1180, 930, 6.5)
def fmtpt(q): return '(' + ', '.join(f'{v:g}' if abs(v - round(v)) < 1e-6 else f'{v:.2f}' for v in (round(q[0], 2), round(q[1], 2))) + ')'
beat(p, '''Example: clip the polygon twenty, twenty; ninety, thirty; sixty, eighty; zero, sixty, against the window ten, ten to eighty, seventy.''',
     T(0, 'Polygon (20, 20), (90, 30), (60, 80), (0, 60);  window (10, 10)-(80, 70)', size=31, color='black'),
     Box(*fH3(10, 70), 70 * 6.5, 60 * 6.5, None, 'black'), Poly([fH3(*q) for q in SH_POLY + [SH_POLY[0]]], 'grey', 3))
beat(p, f'''Left edge, x equals ten: the vertex zero, sixty is outside. The edge coming in from sixty, eighty crosses at ten, sixty-three point three three, and the edge going to twenty, twenty crosses at ten, forty. So zero, sixty is replaced by those two points.
Right edge, x equals eighty: the vertex ninety, thirty is outside. It's replaced by eighty, twenty-eight point five seven and eighty, forty-six point six seven.''',
     T(2, 'left:   ' + ', '.join(fmtpt(q) for q in shs[0][1]), size=26, color='blue'),
     T(3, 'right:  ' + ', '.join(fmtpt(q) for q in shs[1][1]), size=26, color='blue'))
beat(p, f'''Bottom edge, y equals ten: every vertex is above it, so nothing changes. Top edge, y equals seventy: the vertex sixty, eighty is outside, and it's replaced by sixty-six, seventy and thirty, seventy.
The final clipped polygon has seven vertices.''',
     T(4, 'bottom: no change', size=26, color='blue'),
     T(5, 'top:    ' + ', '.join(fmtpt(q) for q in shs[3][1]), size=26, color='blue'),
     Poly([fH3(*q) for q in shs[3][1] + [shs[3][1][0]]], 'green', 5),
     T(7, f'final: [h:{len(shs[3][1])} vertices] (green)', size=32, color='black'))

p = page('Weiler-Atherton Polygon Clipping', 21)
beat(p, '''Sutherland-Hodgman works well for convex polygons. But when a concave polygon is clipped into two separate pieces, it joins them with extra edges along the window boundary, which are wrong.
Weiler-Atherton fixes this. It walks around the polygon. When it leaves the window, it follows the window boundary, and when it comes back in, it follows the polygon again. Each walk produces one separate piece.''',
     T(0, 'S-H on a [r:concave] polygon can add false edges along the window border', size=33, color='black'),
     T(1, '[h:Weiler-Atherton]: walk the polygon; at an exit point follow the window boundary; at an entry follow the polygon', size=30, color='black'))
beat(p, '''Here's the comparison. Sutherland-Hodgman is simple and good for convex polygons. Weiler-Atherton handles concave polygons correctly and can produce several output polygons, but it's more complex.''',
     Tab(180, L(4), [380, 560, 600], 60, [['', 'Sutherland-Hodgman', 'Weiler-Atherton'], ['Method', 'clip against one edge at a time', 'walk polygon + window boundary'],
                                         ['Concave polygons', 'may add false edges', 'handled correctly'], ['Output', 'one polygon', 'one or more polygons'],
                                         ['Complexity', 'simple', 'more complex']], color='blue', size=30),
     Stamp(1500, L(12), '5 MARKS', rot=-6))
