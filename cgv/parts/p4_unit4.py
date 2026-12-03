# ===================================================================================== CH 22: 3D DISPLAY & POLYGON SURFACES
p = chapter(22, 'Unit four. Chapter twenty-two. Three-dimensional display methods, and polygon surfaces.')
def cube(f, ox, oy, s, dx, dy, color='blue'):
    A = [(ox, oy), (ox + s, oy), (ox + s, oy + s), (ox, oy + s)]; B = [(x + dx, y + dy) for x, y in A]
    return [Poly([f(*q) for q in A + [A[0]]], color, 4), Poly([f(*q) for q in B + [B[0]]], color, 3)] + [Ln([f(*a), f(*b)], color, 3) for a, b in zip(A, B)]

p = page('3D Display Methods', 22)
beat(p, '''A screen is flat, so 3D objects must be shown in 2D, in a way that still looks three-dimensional. There are several display methods. Parallel projection keeps parallel lines parallel, so sizes are kept: used in engineering drawings. Perspective projection makes far things smaller, like our eyes see.''',
     *Bul(0, '[h:Parallel projection]: parallel lines stay parallel; true sizes (engineering drawings)', size=31),
     *Bul(1, '[h:Perspective projection]: far objects look smaller (realistic)', size=31))
beat(p, '''Depth cueing makes far parts dimmer, so we can sense depth. Visible line and surface identification hides the parts that are behind other parts. Surface rendering adds light and shade. Exploded and cutaway views show the inside parts of an object. And stereoscopic views show a slightly different image to each eye, for true 3D, as in V R headsets.''',
     *Bul(3, '[h:Depth cueing]: far parts drawn dimmer', size=31), *Bul(4, '[h:Visible line / surface identification]: hide what is behind', size=31),
     *Bul(5, '[h:Surface rendering]: light, shade, texture', size=31), *Bul(6, '[h:Exploded / cutaway views]: show inner parts', size=31),
     *Bul(7, '[h:3D stereoscopic views]: a different image for each eye (VR headsets)', size=31),
     Stamp(1500, L(9), '5 MARKS', rot=-6))

p = page('Polygon Tables', 22)
VV = {'V1': (300, 700), 'V2': (500, 380), 'V3': (700, 700), 'V4': (900, 420), 'V5': (1000, 700)}
beat(p, '''Most 3D objects are stored as polygon surfaces: a mesh of flat polygons. We keep the data in tables. Geometric tables hold the shape; attribute tables hold properties like colour and transparency.
Here's an object with five vertices, V one to V five, and two surfaces: a triangle S one, and a quadrilateral S two.''',
     *[Ln([VV[a], VV[b]], 'blue', 4) for a, b in [('V1', 'V2'), ('V2', 'V3'), ('V3', 'V1'), ('V3', 'V4'), ('V4', 'V5'), ('V5', 'V3')]],
     *[x for k, (vx, vy) in VV.items() for x in (Ell(vx - 8, vy - 8, 16, 16, None, 'red', fill='pink'), T(0, k, x=vx - 20, y=vy + (40 if vy > 600 else -16), size=26, color='red'))],
     T(0, 'S1', x=490, y=620, size=34, font='bold', color='green'), T(0, 'S2', x=850, y=640, size=34, font='bold', color='green'))
beat(p, '''The geometric data uses three tables. The vertex table stores the x, y, z coordinates of every vertex. The edge table stores each edge as a pair of vertices. And the polygon surface table stores each surface as a list of its edges.
Storing edges separately means each shared edge is stored and drawn only once.''',
     Tab(1180, 236, [120, 300], 46, [['Vertex', 'coordinates'], ['V1', 'x₁, y₁, z₁'], ['V2', 'x₂, y₂, z₂'], ['V3', 'x₃, y₃, z₃'], ['V4', 'x₄, y₄, z₄'], ['V5', 'x₅, y₅, z₅']], color='blue', size=26),
     Tab(1180, 236 + 46 * 6 + 20, [120, 200], 44, [['Edge', 'vertices'], ['E1', 'V1, V2'], ['E2', 'V2, V3'], ['E3', 'V3, V1'], ['E4', 'V3, V4'], ['E5', 'V4, V5'], ['E6', 'V5, V3']], color='blue', size=26),
     Tab(1180, 236 + 46 * 6 + 20 + 44 * 7 + 20, [120, 260], 44, [['Surface', 'edges'], ['S1', 'E1, E2, E3'], ['S2', 'E3, E4, E5, E6']], color='blue', size=26))
beat(p, '''We can also check the tables for errors: every vertex must be an end of at least two edges, every edge must belong to at least one polygon, and every polygon must be closed.''',
     T(14, 'Checks: every vertex in ≥ 2 edges · every edge in ≥ 1 polygon · every polygon closed', size=25, color='green'))

p = page('Plane Equations and Meshes', 22)
A_, B_, C_, D_ = plane(*PLANE_PTS)
beat(p, '''Each polygon lies in a plane, with equation A x plus B y plus C z plus D equals zero. The vector A, B, C is the normal, perpendicular to the plane. To find it from three vertices, take the cross product of two edge vectors.
Example: the points one, zero, zero; zero, one, zero; and zero, zero, one. P two minus P one is minus one, one, zero. P three minus P one is minus one, zero, one. Their cross product is one, one, one. So A, B and C are one, and D is minus one. The plane is x plus y plus z minus one equals zero.''',
     T(0, 'Plane: [h:Ax + By + Cz + D = 0],   normal N = (A, B, C) = (P₂ - P₁) × (P₃ - P₁)', size=33, color='black'),
     T(1, 'P₁(1, 0, 0), P₂(0, 1, 0), P₃(0, 0, 1):  (-1, 1, 0) × (-1, 0, 1) = (1, 1, 1)', x=220, size=31),
     T(2, f'A = B = C = {A_},  D = -(A·x₁ + B·y₁ + C·z₁) = {D_}   ->   [h:x + y + z - 1 = 0]', x=220, size=31, color='black'))
beat(p, '''The plane equation tells us where a point is. Put the point into the equation. Less than zero: the point is behind the plane, inside the object. Greater than zero: in front, outside. Equal to zero: on the plane.
For the point two, three, four: two plus three plus four minus one is eight, greater than zero, so it's outside.''',
     T(4, 'Ax + By + Cz + D:  < 0 inside (behind),  > 0 outside (in front),  = 0 on the plane', size=31, color='black'),
     T(5, '(2, 3, 4): 2 + 3 + 4 - 1 = [h:8 > 0]  ->  outside', x=220, size=31))
beat(p, '''A polygon mesh is a quick way to store many connected polygons. A triangle strip with n vertices gives n minus two triangles, because each new vertex adds one triangle. A quadrilateral mesh with n by m vertices gives n minus one times m minus one quadrilaterals.''',
     *[Ln([(220 + 120 * k, 880 if k % 2 == 0 else 720), (220 + 120 * (k + 1), 880 if (k + 1) % 2 == 0 else 720)], 'blue', 3) for k in range(6)],
     Ln([(220, 880), (460, 880), (700, 880), (940, 880)], 'blue', 3), Ln([(340, 720), (580, 720), (820, 720)], 'blue', 3),
     T(0, 'triangle strip: 7 vertices -> 5 triangles', x=220, y=950, size=28, color='green'),
     *[Ln([(1150 + 110 * i, 700), (1150 + 110 * i, 920)], 'blue', 3) for i in range(5)], *[Ln([(1150, 700 + 110 * j), (1590, 700 + 110 * j)], 'blue', 3) for j in range(3)],
     T(0, 'quad mesh: 5 × 3 vertices -> 4 × 2 = 8 quads', x=1150, y=970, size=28, color='green'))

# ===================================================================================== CH 23: CURVES & QUADRICS
p = chapter(23)

p = page('Curved Lines and Surfaces', 23)
beat(p, '''Curves can be written in three forms. Explicit: y equals f of x, like y equals x squared. But this can't describe a full circle, which has two y values for one x. Implicit: f of x, y equals zero, like x squared plus y squared minus r squared equals zero.
Parametric: x and y are both functions of a parameter u. A circle is x equals r cos u, y equals r sin u.''',
     T(0, '[h:Explicit]: y = f(x)   e.g. y = x²   (one y per x: cannot draw a full circle)', size=32, color='black'),
     T(1, '[h:Implicit]: f(x, y) = 0   e.g. x² + y² - r² = 0', size=32, color='black'),
     T(2, '[h:Parametric]: x = x(u), y = y(u)   e.g. x = r cos u, y = r sin u,  0 ≤ u ≤ 2π', size=32, color='black'))
beat(p, '''Graphics prefers the parametric form. It's easy to draw: just step u from start to end and join the points. It handles closed and looping curves, it doesn't depend on the axes, and it's easy to transform.''',
     T(4, 'Graphics prefers [h:parametric]: easy to plot (step u), handles closed curves, axis-independent', size=32, color='green'))

p = page('Quadric Surfaces', 23)
beat(p, '''Quadric surfaces are described by second-degree equations. The most common are the sphere, the ellipsoid and the torus.
A sphere with centre at the origin and radius r: x squared plus y squared plus z squared equals r squared. Its parametric form uses two angles: x equals r cos phi cos theta, y equals r cos phi sin theta, and z equals r sin phi.''',
     T(0, '[h:Sphere]:  x² + y² + z² = r²', size=34, color='black'),
     T(1, 'x = r cos φ cos θ,  y = r cos φ sin θ,  z = r sin φ   (-π/2 ≤ φ ≤ π/2,  -π ≤ θ ≤ π)', x=220, size=28),
     Ell(1480, 250, 240, 240, None, 'blue'), Ell(1480, 340, 240, 60, None, 'blue'), T(0, 'sphere', x=1560, y=530, size=28, color='blue'))
beat(p, '''An ellipsoid is a stretched sphere with three radii, r x, r y and r z: x over r x squared, plus y over r y squared, plus z over r z squared, equals one.''',
     T(3, '[h:Ellipsoid]:  (x / rₓ)² + (y / rᵧ)² + (z / r_z)² = 1', size=34, color='black'),
     Ell(1250, 600, 380, 200, None, 'blue'), Ell(1250, 670, 380, 60, None, 'blue'), T(0, 'ellipsoid', x=1380, y=840, size=28, color='blue'))
beat(p, '''A torus is a doughnut shape. It's made by rotating a circle of radius r around an axis, at distance R from the circle's centre. Its equation is: square root of x squared plus y squared, minus R, all squared, plus z squared, equals r squared.''',
     T(5, '[h:Torus]:  ( √(x² + y²) - R )² + z² = r²    (circle of radius r swept at distance R)', size=32, color='black'),
     Ell(300, 700, 560, 220, None, 'blue'), Ell(460, 780, 240, 70, None, 'blue'), T(0, 'torus', x=520, y=960, size=28, color='blue'))

# ===================================================================================== CH 24: SPLINES
p = chapter(24, 'Chapter twenty-four. Spline representation, and cubic spline interpolation.')
fSp = mapper(1150, 760, 70)
CP = [(0, 0), (1, 3), (4, 3), (5, 0)]

p = page('Spline Representation', 24)
beat(p, '''Originally, a spline was a flexible strip that draftsmen bent through fixed points to draw smooth curves. In graphics, a spline is a smooth curve made of polynomial pieces, shaped by a set of control points.
If the curve passes through every control point, it's an interpolation spline. If it only passes near them, following their general shape, it's an approximation spline.''',
     T(0, 'Spline: smooth curve made of polynomial pieces, shaped by [h:control points]', size=33, color='black'),
     T(1, '[h:Interpolation]: passes through every control point.   [h:Approximation]: passes near them', size=31, color='black'),
     Poly([fSp(*q) for q in CP], 'grey', 2), *[Ell(fSp(*q)[0] - 8, fSp(*q)[1] - 8, 16, 16, None, 'red', fill='pink') for q in CP],
     Poly([fSp(*bezier(CP, k / 30)) for k in range(31)], 'blue', 4), T(0, 'approximating curve', x=fSp(1.4, 2.4)[0] - 20, y=fSp(1.4, 2.4)[1] + 60, size=26, color='blue'))
beat(p, '''The polygon joining the control points is called the control graph, or characteristic polygon. The convex hull is the smallest convex shape that contains all the control points, like a rubber band around them. Many splines always stay inside their convex hull, which keeps them well-behaved.''',
     T(3, '[h:Control graph]: polygon through the control points (grey)', size=31), T(4, '[h:Convex hull]: rubber band around all the control points', size=31))

p = page('Continuity Conditions', 24)
beat(p, '''A long curve is made by joining pieces. How smoothly they join is called continuity. Parametric continuity: C zero means the pieces meet. C one means they also have the same first derivative, the same tangent, so there's no sharp corner. C two means the same second derivative, the same bending, which is needed for very smooth motion paths.''',
     T(0, '[h:C⁰]: pieces meet  ·  [h:C¹]: same tangent (1st derivative)  ·  [h:C²]: same 2nd derivative', size=32, color='black'))
beat(p, '''Geometric continuity is a weaker form. G zero is the same as C zero. G one means the tangent directions are the same, but the lengths can differ. G two means the same for the second derivative.''',
     T(2, '[h:G¹]: tangent [h:directions] equal (lengths may differ);  G² similar for 2nd derivative', size=32, color='black'),
     Stamp(1500, L(4), 'C0  C1  C2', rot=-6))

p = page('Cubic Hermite Spline', 24)
fHm = mapper(1150, 880, 120)
beat(p, '''Cubic splines are the most common: each piece is a cubic polynomial in u, from zero to one. A cubic gives enough flexibility for smooth joins, without wild wiggles.
A Hermite spline piece is defined by its two end points, P zero and P one, and the tangents at those ends, D zero and D one.''',
     T(0, 'Each piece:  P(u) = a·u³ + b·u² + c·u + d,   0 ≤ u ≤ 1', size=34, color='black'),
     T(1, '[h:Hermite]: given end points P₀, P₁ and end tangents D₀, D₁', size=34, color='black'))
beat(p, '''The Hermite blending functions are: for P zero, two u cubed minus three u squared plus one. For P one, minus two u cubed plus three u squared. For D zero, u cubed minus two u squared plus u. For D one, u cubed minus u squared.
P of u is the sum of each blending function times its point or tangent.''',
     T(3, 'P(u) = P₀(2u³ - 3u² + 1) + P₁(-2u³ + 3u²) + D₀(u³ - 2u² + u) + D₁(u³ - u²)', size=33, color='black'))
beat(p, '''Example: P zero is zero, zero; P one is four, zero; D zero is four, four; and D one is four, minus four. At u equals half, the blending values are a half, a half, one eighth, and minus one eighth.
So P of half is half of zero, zero, plus half of four, zero, plus one eighth of four, four, minus one eighth of four, minus four. That's two, one. The curve rises from zero, zero, peaks at two, one, and comes back down to four, zero.''',
     T(5, 'P₀(0, 0), P₁(4, 0), D₀(4, 4), D₁(4, -4),  u = ½:  blend = ½, ½, ⅛, -⅛', size=31, color='red'),
     T(6, 'P(½) = ½(0, 0) + ½(4, 0) + ⅛(4, 4) - ⅛(4, -4) = [h:(2, 1)]', size=33, color='black'),
     *Axes(fHm, (-.3, 4.6), (-.3, 1.4), ticks=False), Poly([fHm(*hermite((0, 0), (4, 0), (4, 4), (4, -4), k / 30)) for k in range(31)], 'blue', 4),
     Ell(fHm(2, 1)[0] - 9, fHm(2, 1)[1] - 9, 18, 18, None, 'red', fill='pink'), T(0, '(2, 1)', x=fHm(2, 1)[0] - 30, y=fHm(2, 1)[1] - 22, size=26, color='red'))

p = page('Natural and Cardinal Splines', 24)
beat(p, '''Other cubic interpolation splines. A natural cubic spline passes through all the points with C two continuity everywhere. But we must solve a system of equations for the whole curve, and moving one point changes the entire curve: no local control.''',
     T(0, '[h:Natural cubic spline]: C² everywhere; solve a system for all pieces; [r:no local control]', size=31, color='black'))
beat(p, '''A cardinal spline doesn't need the tangents to be given. It computes the tangent at each point from its two neighbours: half of one minus t, times P k plus one minus P k minus one. Here t is the tension: it controls how tight the curve is. With t equal to zero, it's called a Catmull-Rom spline.
Kochanek-Bartels splines add two more controls, bias and continuity.''',
     T(2, '[h:Cardinal spline]: Dₖ = ½(1 - t)(Pₖ₊₁ - Pₖ₋₁),   t = tension;   t = 0 -> Catmull-Rom', size=31, color='black'),
     T(3, '[h:Kochanek-Bartels]: adds bias and continuity parameters', size=31, color='black'),
     Tab(180, L(5), [380, 420, 380, 420], 58, [['Spline', 'Tangents', 'Continuity', 'Local control?'], ['Hermite', 'given by the user', 'C¹', 'yes'],
                                             ['Natural cubic', 'solved for all', 'C²', 'no'], ['Cardinal', 'from neighbours + tension', 'C¹', 'yes']], color='blue', size=30))

# ===================================================================================== CH 25: BEZIER
p = chapter(25)

p = page('Bezier Curves', 25)
beat(p, '''Bezier curves were made by Pierre Bezier for designing car bodies at Renault. They are approximation splines, very popular in design tools and fonts. With n plus one control points, P zero to P n, the curve is the sum of P k times a blending function, B E Z k n of u.''',
     T(0, '[h:P(u) = Σ Pₖ · BEZₖ,ₙ(u)],   0 ≤ u ≤ 1,   n + 1 control points -> degree n', size=34, color='black'))
beat(p, '''The blending functions are the Bernstein polynomials: n choose k, times u to the k, times one minus u to the n minus k. For a cubic Bezier curve, with four control points, they are: one minus u cubed; three u times one minus u squared; three u squared times one minus u; and u cubed.''',
     T(2, 'BEZₖ,ₙ(u) = C(n, k) · uᵏ · (1 - u)ⁿ⁻ᵏ     (Bernstein polynomials)', size=34, color='black'),
     T(3, 'Cubic (4 points):  (1 - u)³,   3u(1 - u)²,   3u²(1 - u),   u³', x=220, size=33, color='red'))
beat(p, '''In matrix form: P of u equals the row u cubed, u squared, u, one, times the Bezier matrix, times the four control points. The Bezier matrix is minus one, three, minus three, one; three, minus six, three, zero; minus three, three, zero, zero; one, zero, zero, zero.''',
     *Mat(1250, L(5), [['-1', '3', '-3', '1'], ['3', '-6', '3', '0'], ['-3', '3', '0', '0'], ['1', '0', '0', '0']], cw=80, rh=50, size=30),
     T(6, 'P(u) = [u³ u² u 1] · M_Bez · [P₀ P₁ P₂ P₃]ᵀ', size=32, color='black'), T(0, 'M_Bez =', x=1110, y=L(7) + 10, size=30, color='black'))

p = page('Bezier: Worked Example', 25)
fB = mapper(1100, 860, 110)
lev = casteljau(BEZ, .5)
beat(p, '''Example: control points P zero zero, zero; P one one, three; P two four, three; P three five, zero. Find the point at u equals half. The blending values are one eighth, three eighths, three eighths, one eighth.
x is three eighths of one, plus three eighths of four, plus one eighth of five: two point five. y is three eighths of three plus three eighths of three: two point two five. So P of half is two point five, two point two five.''',
     T(0, 'P₀(0, 0), P₁(1, 3), P₂(4, 3), P₃(5, 0);   u = ½: blend = ⅛, ⅜, ⅜, ⅛', size=31, color='black'),
     T(1, 'x = ⅜·1 + ⅜·4 + ⅛·5 = 2.5,   y = ⅜·3 + ⅜·3 = 2.25   ->   [h:P(½) = (2.5, 2.25)]', size=31, color='black'),
     *Axes(fB, (-.3, 5.6), (-.3, 3.5), ticks=False), Poly([fB(*q) for q in BEZ], 'grey', 2),
     *[Ell(fB(*q)[0] - 8, fB(*q)[1] - 8, 16, 16, None, 'red', fill='pink') for q in BEZ],
     *[T(0, f'P{k}', x=fB(*q)[0] - 10, y=fB(*q)[1] - 18, size=24, color='red') for k, q in enumerate(BEZ)],
     Poly([fB(*bezier(BEZ, k / 40)) for k in range(41)], 'blue', 5))
beat(p, '''Here are more points: at u zero, it's P zero. At u a quarter, one point zero six, one point six nine. At three quarters, three point nine four, one point six nine. At u one, it's P three. The curve is symmetric because the control points are.''',
     Tab(180, L(3), [150, 300], 50, [['u', 'P(u)']] + [[f'{u:g}', str(bezier(BEZ, u))] for u in (0, .25, .5, .75, 1)], color='blue', size=29, fills={(3, 1): 'yellow'}))
beat(p, '''There's also a lovely geometric way, de Casteljau's method. At u equals half, take midpoints of the control polygon's three edges. Then midpoints of the two new segments. Then the midpoint of the last segment. That final point is exactly two point five, two point two five.''',
     Poly([fB(*q) for q in lev[1]], 'green', 3), Poly([fB(*q) for q in lev[2]], 'green', 3),
     Ell(fB(*lev[3][0])[0] - 10, fB(*lev[3][0])[1] - 10, 20, 20, None, 'green', fill='green'),
     T(10, "de Casteljau: repeated midpoints -> " + ' -> '.join(str(len(l)) for l in lev) + ' points -> (2.5, 2.25)', size=30, color='green'))

p = page('Bezier Properties and Surfaces', 25)
beat(p, '''Properties to write in the exam. The curve starts at the first control point and ends at the last. The tangent at the start points along P zero P one, and at the end along P two P three. The curve always lies inside the convex hull of its control points. The blending functions add up to one.
The degree is one less than the number of control points, and the control is global: moving any one point changes the whole curve.''',
     *Bul(0, 'passes through [h:P₀ and Pₙ] only', size=31), *Bul(1, 'tangent at the start along P₀P₁, at the end along Pₙ₋₁Pₙ', size=31),
     *Bul(2, 'lies inside the [h:convex hull]', size=31), *Bul(3, 'blending functions add up to 1', size=31),
     *Bul(4, 'degree = number of control points - 1', size=31), *Bul(5, '[r:global control]: moving one point changes the whole curve', size=31))
beat(p, '''A Bezier surface uses a grid of control points, and two parameters, u and v. P of u, v is the double sum of P j k times B E Z j m of v times B E Z k n of u. A bicubic patch uses a four by four grid: sixteen control points.''',
     T(8, '[h:Bezier surface]: P(u, v) = Σⱼ Σₖ Pⱼₖ · BEZⱼ,ₘ(v) · BEZₖ,ₙ(u)    bicubic: 4 × 4 = 16 points', size=31, color='black'),
     *[Ln([(300 + 150 * i + 30 * j, 700 + 60 * j), (300 + 150 * i + 30 * (j + 1), 700 + 60 * (j + 1))], 'grey', 2) for i in range(4) for j in range(3)],
     *[Ln([(300 + 30 * j, 700 + 60 * j), (750 + 30 * j, 700 + 60 * j + (0 if j % 3 == 0 else -40))], 'grey', 2) for j in range(4)],
     *[Ell(300 + 150 * i + 30 * j - 7, 700 + 60 * j - 7, 14, 14, None, 'red', fill='pink') for i in range(4) for j in range(4)],
     T(0, '4 × 4 control grid', x=900, y=800, size=28, color='red'))

# ===================================================================================== CH 26: B-SPLINES
p = chapter(26)

p = page('B-Spline Curves', 26)
beat(p, '''Bezier curves have two limits: the degree grows with the number of control points, and the control is global. B-splines fix both. The degree can be chosen independently of the number of points, and each control point affects only a few nearby pieces: local control.''',
     T(0, 'B-splines: degree [h:independent] of the number of points  ·  [h:local control]', size=34, color='black'))
beat(p, '''The curve is P of u equals the sum of P k times B k d of u, where d is the order, one more than the degree. The blending functions are defined by the Cox-de Boor recursion, over a knot vector: a list of u values where the pieces join.''',
     T(2, 'P(u) = Σ Pₖ · Bₖ,d(u)     (d = order = degree + 1)', size=34, color='black'),
     T(3, 'Bₖ,₁(u) = 1 if uₖ ≤ u < uₖ₊₁, else 0', x=220, size=31),
     T(4, 'Bₖ,d(u) = (u - uₖ)/(uₖ₊d₋₁ - uₖ) · Bₖ,d₋₁(u) + (uₖ₊d - u)/(uₖ₊d - uₖ₊₁) · Bₖ₊₁,d₋₁(u)', x=220, size=31))
beat(p, '''Knot vectors come in three kinds. Uniform: equally spaced, like zero, one, two, three, and so on. Open uniform: the end knots are repeated d times, like zero, zero, zero, one, two, three, three, three, which makes the curve start and end at the first and last control points. And non-uniform: any spacing.''',
     T(6, 'Knot vectors:  [h:uniform] 0, 1, 2, 3, ...  ·  [h:open uniform] 0, 0, 0, 1, 2, 3, 3, 3  ·  non-uniform', size=31, color='black'))

p = page('Uniform Cubic B-Spline: Example', 26)
fBs = mapper(1100, 860, 110)
beat(p, '''For a uniform cubic B-spline, each piece uses four control points, with these blending functions: one minus u cubed over six; three u cubed minus six u squared plus four, over six; minus three u cubed plus three u squared plus three u plus one, over six; and u cubed over six.''',
     T(0, 'b₀ = (1 - u)³/6,  b₁ = (3u³ - 6u² + 4)/6,  b₂ = (-3u³ + 3u² + 3u + 1)/6,  b₃ = u³/6', size=31, color='black'))
s0, s1, sh = bspline3(BEZ, 0), bspline3(BEZ, 1), bspline3(BEZ, .5)
beat(p, f'''Use the same four control points as the Bezier example. At u equals zero, the blending values are one sixth, four sixths, one sixth, zero. So the start point is P zero plus four P one plus P two, over six: one point three three, two point five.
At u equals one, it's P one plus four P two plus P three, over six: three point six seven, two point five. At u half, two point five, two point eight eight.''',
     T(1, f'u = 0:  (P₀ + 4P₁ + P₂)/6 = ((0 + 4 + 4)/6, (0 + 12 + 3)/6) = [h:{s0}]', size=31, color='black'),
     T(2, f'u = 1:  (P₁ + 4P₂ + P₃)/6 = {s1}      u = ½: {sh}', size=31, color='black'),
     *Axes(fBs, (-.3, 5.6), (-.3, 3.5), ticks=False), Poly([fBs(*q) for q in BEZ], 'grey', 2),
     *[Ell(fBs(*q)[0] - 8, fBs(*q)[1] - 8, 16, 16, None, 'red', fill='pink') for q in BEZ],
     Poly([fBs(*bezier(BEZ, k / 40)) for k in range(41)], 'grey', 2), Poly([fBs(*bspline3(BEZ, k / 30)) for k in range(31)], 'green', 6),
     T(0, 'B-spline (green)', x=fBs(1.4, 3.2)[0], y=fBs(1.4, 3.2)[1], size=26, color='green'), T(0, 'Bezier (grey)', x=fBs(3.3, .9)[0], y=fBs(3.3, .9)[1], size=26, color='grey'))
beat(p, '''Notice that the B-spline piece doesn't pass through any control point. It stays even closer inside the control polygon than the Bezier curve, and it's smoother. When we add more points, new pieces join with C two continuity.''',
     T(4, 'passes through [r:no] control point; joins with [h:C²] continuity', size=31, color='black'))

p = page('Bezier vs B-Spline', 26)
beat(p, '''This comparison is asked very often. Bezier: the degree depends on the number of points, the control is global, and the curve passes through the end points. B-spline: the degree is independent, the control is local, and the curve passes through the end points only with an open uniform knot vector. Both stay inside the convex hull.''',
     Tab(180, 236, [380, 580, 600], 60, [['', 'Bezier', 'B-spline'], ['Degree', 'number of points - 1', 'chosen independently'], ['Control', 'global', 'local'],
                                         ['End points', 'always passes through', 'only with open uniform knots'], ['Convex hull', 'inside', 'inside (tighter)'],
                                         ['Continuity of joins', 'must be arranged', 'C² automatically (cubic)'], ['Blending', 'Bernstein polynomials', 'Cox-de Boor recursion']],
         color='blue', size=30))
beat(p, '''B-spline surfaces work just like Bezier surfaces: P of u, v is the double sum of control points times B-spline blending functions in u and in v. They're used for car bodies, aircraft and character models. NURBS, non-uniform rational B-splines, extend them, and are the standard in CAD.''',
     T(9, '[h:B-spline surface]: P(u, v) = Σ Σ Pₖ₁ₖ₂ · Bₖ₁,d₁(u) · Bₖ₂,d₂(v)    NURBS = the CAD standard', size=31, color='black'),
     Stamp(1500, L(11), 'MOST ASKED', rot=-6))

# ===================================================================================== CH 27: 3D TRANSFORMATIONS
p = chapter(27)

p = page('3D Translation and Scaling', 27)
beat(p, '''In 3D, we use four by four matrices, with homogeneous coordinates x, y, z, one. Translation adds t x, t y, t z. Example: move the point two, three, four by two, minus one, three: it goes to four, two, seven.''',
     T(0, 'Point -> (x, y, z, 1);  every transformation is a [h:4 × 4] matrix', size=34, color='black'),
     T(1, 'Translation', x=200, size=32, color='red'),
     *Mat(200, L(2) - 10, [['1', '0', '0', 'tₓ'], ['0', '1', '0', 'tᵧ'], ['0', '0', '1', 't_z'], ['0', '0', '0', '1']], cw=80, rh=50, size=30),
     T(0, f'P(2, 3, 4) + (2, -1, 3) = {apply3(T3(2, -1, 3), P3)}', x=600, y=L(3), size=31, color='black'))
beat(p, f'''Scaling multiplies by s x, s y and s z. Doubling two, three, four gives four, six, eight. But that also moves it away from the origin. To scale about a fixed point, use the same three steps as in 2D: translate, scale, translate back. Doubling about one, one, one gives three, five, seven.''',
     T(7, 'Scaling', x=200, size=32, color='red'),
     *Mat(200, L(8) - 10, [['sₓ', '0', '0', '0'], ['0', 'sᵧ', '0', '0'], ['0', '0', 's_z', '0'], ['0', '0', '0', '1']], cw=80, rh=50, size=30),
     T(0, f'S(2, 2, 2) · (2, 3, 4) = {apply3(S3(2, 2, 2), P3)}', x=600, y=L(9), size=31, color='black'),
     T(0, f'about (1, 1, 1): T(1,1,1) · S · T(-1,-1,-1) -> [h:{apply3(mm(T3(1, 1, 1), mm(S3(2, 2, 2), T3(-1, -1, -1))), P3)}]', x=600, y=L(10), size=31, color='black'))

p = page('3D Rotation about the Axes', 27)
beat(p, '''In 3D, we rotate about an axis. About the z-axis, z stays the same, and x and y change exactly as in 2D. About the x-axis, x stays, and y and z change. About the y-axis, y stays, and z and x change.
An easy way to remember: replace x by y, y by z, and z by x, in a cycle, to get the next formula.''',
     T(0, '[h:z-axis]: x\' = x cos θ - y sin θ,   y\' = x sin θ + y cos θ,   z\' = z', size=32, color='black'),
     T(1, '[h:x-axis]: y\' = y cos θ - z sin θ,   z\' = y sin θ + z cos θ,   x\' = x', size=32, color='black'),
     T(2, '[h:y-axis]: z\' = z cos θ - x sin θ,   x\' = z sin θ + x cos θ,   y\' = y', size=32, color='black'),
     T(3, 'cyclic rule: x -> y -> z -> x', size=32, color='green'))
beat(p, '''Example: rotate the point two, three, four by ninety degrees. About the z-axis: x dash is minus three, y dash is two, z stays four. About the x-axis: y dash is minus four, z dash is three, giving two, minus four, three. About the y-axis: z dash is minus two, x dash is four, giving four, three, minus two.''',
     Tab(180, L(5), [320, 420, 380], 58, [['θ = 90°, P(2, 3, 4)', 'formula', 'result']] +
         [[f'about {ax}', fm, str(apply3(R3(ax, 90), P3)).replace('.0', '')] for ax, fm in [('z', "x' = -y, y' = x"), ('x', "y' = -z, z' = y"), ('y', "z' = -x, x' = z")]],
         color='blue', size=30))

p = page('Rotation about an Arbitrary Axis', 27)
beat(p, '''To rotate about any axis, through two points P one and P two, we move the axis onto the z-axis, rotate, and move it back. Seven steps. One: translate so that P one is at the origin. Two: rotate about x so the axis lies in the x z plane. Three: rotate about y so the axis lies along z.''',
     *[T(i, s, x=200, size=31, color='blue') for i, s in enumerate([
         '1. Translate: P₁ to the origin  T(-x₁, -y₁, -z₁)', '2. Rotate about x by α: axis into the xz-plane', '3. Rotate about y by β: axis onto the z-axis'])])
beat(p, '''Four: rotate by theta about the z-axis. Then undo the first three, in reverse order: five, the inverse y rotation; six, the inverse x rotation; and seven, the inverse translation.
So R of theta is T inverse, times R x inverse, times R y inverse, times R z of theta, times R y, times R x, times T.''',
     *[T(3 + i, s, x=200, size=31, color='blue') for i, s in enumerate([
         '4. Rotate about z by θ  (the actual rotation)', '5. Inverse of step 3', '6. Inverse of step 2', '7. Inverse of step 1'])],
     T(8, '[h:R(θ) = T⁻¹ · Rₓ⁻¹(α) · Rᵧ⁻¹(β) · R_z(θ) · Rᵧ(β) · Rₓ(α) · T]', size=34, color='black'),
     Stamp(1500, L(10), '10 MARKS', rot=-6))
beat(p, '''3D also has reflections and shears. Reflection about the x y plane flips the sign of z. A z-axis shear moves x and y in proportion to z: x dash equals x plus a z, y dash equals y plus b z.''',
     T(11, 'Reflection in the xy-plane: z -> -z     z-shear: x\' = x + a·z,  y\' = y + b·z', size=31, color='green'))

# ===================================================================================== CH 28: 3D VIEWING & PROJECTIONS
p = chapter(28)

p = page('3D Viewing Pipeline', 28)
beat(p, '''3D viewing is like taking a photo with a camera. We choose where the camera is, where it points, which way is up, and the lens. In graphics, these are the view reference point, the view-plane normal N, and the view-up vector V. Together they set up the viewing coordinate system.''',
     T(0, 'Like a camera: [h:view reference point] (position), [h:view-plane normal N] (direction), [h:view-up V]', size=30, color='black'))
beat(p, '''The 3D viewing pipeline: modelling coordinates, world coordinates, viewing coordinates, projection coordinates, normalised coordinates, and finally device coordinates. Clipping against the view volume happens in the normalised stage.''',
     *Flow(180, 360, ['Modelling', 'World', 'Viewing', 'Projection', 'Normalised', 'Device'], w=220, h=80, gap=50, size=26, fill='sky'),
     T(5, 'clipping against the view volume, then map to the viewport', size=31, color='red'))
beat(p, '''A projection turns 3D into 2D. There are two kinds: parallel, where the projection lines are parallel, and perspective, where they meet at a point, the centre of projection, which is the eye.''',
     T(7, '[h:Parallel]: projection lines parallel      [h:Perspective]: lines meet at the centre of projection (eye)', size=31, color='black'))

p = page('Parallel Projection', 28)
fO = mapper(300, 900, 140)
beat(p, '''In orthographic parallel projection, the projection lines are perpendicular to the view plane. We get the front, side and top views of engineering drawings: true lengths, but only two dimensions at a time. Axonometric views show several faces; the isometric view foreshortens all three axes equally.''',
     T(0, '[h:Orthographic]: projectors perpendicular to the view plane: front, side, top views; isometric (all axes equal)', size=31, color='black'))
beat(p, '''In oblique parallel projection, the projection lines hit the view plane at an angle. A point x, y, z maps to x plus z L one cos phi, and y plus z L one sin phi, where phi is the angle of the depth lines.
Cavalier projection uses L one equal to one: depth is drawn at full length. Cabinet uses L one equal to half: depth at half length, which looks more realistic.''',
     T(2, '[h:Oblique]:  xₚ = x + z · L₁ cos φ,   yₚ = y + z · L₁ sin φ', size=34, color='black'),
     T(3, 'Cavalier: L₁ = 1 (full depth)      Cabinet: L₁ = ½ (half depth, looks real)', x=220, size=31),
     *cube(fO, 0, 0, 1.6, 1.6 * .707, 1.6 * .707, 'blue'), T(0, 'cavalier', x=fO(.5, -.3)[0], y=fO(.5, -.3)[1], size=28, color='blue'),
     *cube(fO, 4, 0, 1.6, .8 * .707, .8 * .707, 'green'), T(0, 'cabinet', x=fO(4.5, -.3)[0], y=fO(4.5, -.3)[1], size=28, color='green'))
cv, cb = oblique(P3, 1, 45), oblique(P3, .5, 45)
beat(p, f'''Example: project two, three, four with phi forty-five degrees. Cavalier: x p is two plus four times zero point seven zero seven, four point eight three, and y p is three plus two point eight three, five point eight three. Cabinet: two plus two times zero point seven zero seven, three point four one, and three plus one point four one, four point four one.''',
     T(5, f'P(2, 3, 4), φ = 45°:  cavalier -> [h:{cv}]   cabinet -> [h:{cb}]', size=32, color='black'))

p = page('Perspective Projection', 28)
fV = mapper(260, 610, 60)
pp = perspective((6, 4, 12), 3)
beat(p, '''In perspective projection, all projection lines meet at the eye. Objects farther away look smaller, so the picture looks real. Put the eye at the origin and the view plane at distance d along z. By similar triangles, x p equals x times d over z, and y p equals y times d over z.''',
     T(0, '[h:xₚ = x · d / z,   yₚ = y · d / z]   (eye at origin, view plane at z = d)', size=34, color='black'),
     Arr(*fV(0, 0), *fV(14, 0), 'grey'), Ln([fV(0, 0), fV(12, 4)], 'red', 3), Ln([fV(3, -.6), fV(3, 4.5)], 'blue', 4),
     Ln([fV(12, 0), fV(12, 4)], 'green', 5), T(0, 'eye', x=fV(0, 0)[0] - 30, y=fV(0, 0)[1] + 34, size=26, color='red'),
     T(0, 'view plane z = d', x=fV(3, 4.5)[0] - 60, y=fV(3, 4.5)[1] - 12, size=26, color='blue'), T(0, 'object', x=fV(12, 4)[0] - 30, y=fV(12, 4)[1] - 14, size=26, color='green'),
     T(0, 'z', x=fV(14, 0)[0] + 8, y=fV(14, 0)[1] + 8, size=26, color='grey'))
beat(p, f'''Example: the point six, four, twelve, with d equals three. x p is six times three over twelve, one point five. y p is four times three over twelve, one. So it maps to one point five, one: a quarter of its size, because it's four times farther than the view plane.''',
     T(10, f'(6, 4, 12), d = 3:  xₚ = 6·3/12 = {pp[0]},  yₚ = 4·3/12 = {pp[1]}  ->  [h:({pp[0]}, {pp[1]})]', size=32, color='black'))
beat(p, '''Parallel lines that aren't parallel to the view plane seem to meet at a vanishing point, like railway tracks. One-point perspective has one vanishing point, two-point has two, and three-point has three, depending on how many principal axes cross the view plane.''',
     T(12, 'Vanishing points: [h:1-point], [h:2-point], [h:3-point] perspective (axes cutting the view plane)', size=31, color='black'),
     Stamp(1500, L(14), 'MOST ASKED', rot=-6))

p = page('View Volumes and Projection Transformations', 28)
beat(p, '''The window on the view plane, plus a front and a back clipping plane, makes the view volume: only objects inside it are shown. For parallel projection, the view volume is a rectangular box, a parallelepiped. For perspective projection, it's a frustum: a pyramid with its top cut off.''',
     T(0, 'View volume = window + front & back clipping planes', size=34, color='black'),
     Box(260, 400, 320, 220, None, 'blue'), Box(360, 330, 320, 220, None, 'blue'), Ln([(260, 400), (360, 330)], 'blue', 3), Ln([(580, 400), (680, 330)], 'blue', 3),
     Ln([(580, 620), (680, 550)], 'blue', 3), Ln([(260, 620), (360, 550)], 'blue', 3), T(0, 'parallel: box', x=330, y=690, size=28, color='blue'),
     Box(980, 430, 140, 100, None, 'green'), Box(1240, 350, 300, 260, None, 'green'), *[Ln([a, b], 'green', 3) for a, b in [((980, 430), (1240, 350)), ((1120, 430), (1540, 350)), ((1120, 530), (1540, 610)), ((980, 530), (1240, 610))]],
     T(0, 'perspective: frustum', x=1100, y=690, size=28, color='green'))
beat(p, '''To make clipping easy, both are changed into a standard, canonical view volume. For a general parallel projection, we shear the view volume so the projection lines become perpendicular, and then scale it to the unit cube. For a general perspective projection, we shear so its centre line lies along the z-axis, then scale, which turns the frustum into a regular box. After that, the same simple clipping works for both.''',
     T(10, 'General parallel: [h:shear] (projectors perpendicular) -> [h:scale] to the canonical volume', size=31, color='black'),
     T(11, 'General perspective: [h:shear] (centre line on z) -> [h:scale] (frustum -> box)', size=31, color='black'))
beat(p, '''Finally, the comparison. Parallel projection keeps true sizes and parallel lines, but looks less real. Perspective looks real, but sizes change with distance, so we can't measure from it.''',
     Tab(180, L(12) - 10, [380, 520, 600], 42, [['', 'Parallel', 'Perspective'], ['Projectors', 'parallel', 'meet at the eye'], ['Size', 'true size kept', 'far = smaller']],
         color='blue', size=28))
