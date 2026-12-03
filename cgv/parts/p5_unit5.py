# ===================================================================================== CH 29: ILLUMINATION
p = chapter(29, 'Unit five. Chapter twenty-nine. Light sources and basic illumination models.')

p = page('Light Sources', 29)
beat(p, '''To make pictures look real, we calculate how bright each point of a surface looks. That depends on the light sources. A point source sends light out in all directions from one point, like a bulb. A distributed, or extended, source has a large area, like a tube light. A directional source is so far away that its rays are parallel, like the sun.''',
     *Bul(0, '[h:Point source]: light from one point, in all directions (bulb)', size=32),
     *Bul(1, '[h:Distributed / extended source]: a large glowing area (tube light)', size=32),
     *Bul(2, '[h:Directional source]: very far, parallel rays (sun)', size=32),
     *Bul(3, '[h:Spotlight]: a point source limited to a cone', size=32))
beat(p, '''Ambient light is the general background light, bounced around from all surfaces, so it falls equally on everything. Without it, any part not facing a light would be completely black.
When light hits a surface, part is reflected, part is absorbed, and part may pass through. A dull, matte surface scatters light equally in all directions: diffuse reflection. A shiny surface creates bright highlights: specular reflection.''',
     *Bul(5, '[h:Ambient light]: background light, equal everywhere', size=32),
     T(7, 'Light hitting a surface: reflected + absorbed + transmitted', size=32, color='black'),
     T(8, 'matte -> [h:diffuse] reflection (all directions)    shiny -> [h:specular] highlights', size=32, color='black'))

p = page('Ambient and Diffuse Reflection', 29)
SX0, SY0 = 1250, 760
beat(p, '''The basic illumination model adds three parts: ambient, diffuse and specular. First, ambient: I ambient equals k a times I a, where I a is the ambient light intensity, and k a, between zero and one, is how much ambient light the surface reflects.''',
     T(0, '[h:I_amb = kₐ · Iₐ]      (0 ≤ kₐ ≤ 1)', size=38, color='black'))
beat(p, '''Second, diffuse reflection, also called Lambertian reflection. The surface looks equally bright from every viewing direction, but the brightness depends on the angle theta between the surface normal N and the direction to the light L. I diffuse equals k d times I l times cos theta, which is k d I l times N dot L.
When the light hits head-on, theta is zero and it's brightest. At ninety degrees or more, the surface gets no direct light.''',
     T(2, '[h:I_diff = k_d · I_l · cos θ = k_d · I_l · (N · L)]', size=38, color='black'),
     T(3, 'θ = angle between the normal N and the light direction L;  θ ≥ 90° -> 0', x=220, size=31),
     Ln([(SX0 - 300, SY0), (SX0 + 300, SY0)], 'black', 5), Arr(SX0, SY0, SX0, SY0 - 230, 'blue', 'N', lx=20, ly=0),
     Arr(SX0, SY0, SX0 - 200, SY0 - 115, 'red', 'L', lx=-24, ly=0), T(0, 'θ', x=SX0 - 50, y=SY0 - 100, size=30, color='black'),
     T(0, 'surface', x=SX0 + 200, y=SY0 + 40, size=26, color='grey'))

p = page('Specular Reflection (Phong Model)', 29)
beat(p, '''Third, specular reflection: the bright highlight on shiny things. It's strongest when we look along the reflection direction R, the mirror direction of the light. The Phong model says: I specular equals k s times I l times cos to the power n of phi, where phi is the angle between R and the viewing direction V.''',
     T(0, '[h:I_spec = kₛ · I_l · cosⁿ φ = kₛ · I_l · (R · V)ⁿ]', size=38, color='black'),
     T(1, 'φ = angle between the reflection direction R and the viewer V;   R = 2(N · L)N - L', x=220, size=31),
     Ln([(950, 760), (1550, 760)], 'black', 5), Arr(1250, 760, 1250, 530, 'blue', 'N', lx=20, ly=0),
     Arr(1250, 760, 1050, 645, 'red', 'L', lx=-24, ly=0), Arr(1250, 760, 1450, 645, 'green', 'R', lx=24, ly=0),
     Arr(1250, 760, 1520, 690, 'black', 'V', lx=24, ly=10))
beat(p, '''The exponent n controls the shininess. A large n, a hundred or more, gives a small, sharp highlight, like polished metal. A small n, like one, gives a wide, dull highlight, like paper.
The total intensity is the sum: k a I a, plus k d I l cos theta, plus k s I l cos to the n phi.''',
     T(3, 'n large (100+): small, sharp highlight (metal)     n small (1): broad, dull (paper)', size=31),
     Box(180, L(5) - 10, 1500, 80, None, 'red', fill='pink'),
     T(5, '[k:I = kₐIₐ + k_d I_l cos θ + kₛ I_l cosⁿ φ]', x=220, y=L(5) + 34, size=38, font='bold', color='black'),
     Stamp(300, L(13), 'MOST ASKED', rot=-6))
beat(p, '''Two refinements. Light gets weaker with distance, so we multiply the light terms by an attenuation factor, one over a zero plus a one d plus a two d squared. And for colour, we compute the formula three times, for red, green and blue, with separate coefficients.''',
     T(11, 'attenuation f(d) = 1 / (a₀ + a₁d + a₂d²)  ·  colour: compute separately for R, G, B', size=31, color='green'))

p = page('Illumination: Worked Example', 29)
amb, dif, spe, tot = phong(**PHONG)
beat(p, '''Example: k a is zero point two, and the ambient light I a is zero point five. The light I l is one. k d is zero point six, and the light hits at sixty degrees to the normal. k s is zero point three, the viewer is thirty degrees from R, and n is ten. Find the intensity.''',
     T(0, 'kₐ = 0.2, Iₐ = 0.5;   I_l = 1;   k_d = 0.6, θ = 60°;   kₛ = 0.3, φ = 30°, n = 10', size=32, color='black'))
beat(p, f'''Ambient: zero point two times zero point five, zero point one. Diffuse: zero point six times one times cos sixty, which is half: zero point three. Specular: cos thirty is zero point eight six six. To the power ten, that's zero point two three seven. Times zero point three: zero point zero seven one.
Total: zero point one plus zero point three plus zero point zero seven one, which is zero point four seven one.''',
     T(2, f'ambient  = 0.2 × 0.5 = {amb}', x=220, size=34),
     T(3, f'diffuse  = 0.6 × 1 × cos 60° = 0.6 × 0.5 = {dif}', x=220, size=34),
     T(4, f'specular = 0.3 × 1 × (cos 30°)¹⁰ = 0.3 × 0.866¹⁰ = 0.3 × 0.237 = {spe}', x=220, size=34),
     T(6, f'[h:I = {amb} + {dif} + {spe} = {tot}]', x=220, size=40, color='black'))
beat(p, '''Notice how small the specular part is here: because the viewer is thirty degrees away from the mirror direction, and n is ten, the highlight has mostly faded. At phi equals zero, it would add the full zero point three.''',
     T(9, 'At φ = 0 the specular term would be the full 0.3 -> the highlight', size=31, color='green'))

# ===================================================================================== CH 30: HALFTONING & DITHERING
p = chapter(30)

p = page('Halftone Patterns', 30)
HP = [[], [(0, 1)], [(0, 1), (1, 0)], [(0, 1), (1, 0), (1, 1)], [(0, 0), (0, 1), (1, 0), (1, 1)]]
beat(p, '''Newspapers print with only black ink, but they show grey photos. They use halftoning: small dots of different sizes. From far away, our eyes average them into grey.
On a screen that can show only black or white pixels, we copy this idea: each picture point becomes an n by n grid of pixels, and we turn on more pixels for darker greys.''',
     T(0, '[h:Halftoning]: show greys with only black and white, using patterns of dots', size=34, color='black'))
beat(p, '''With a two by two grid, we can turn on zero, one, two, three or four pixels: five intensity levels. A three by three grid gives ten levels. In general, an n by n grid gives n squared plus one levels on a black and white system.''',
     *[x for k, pat in enumerate(HP) for x in (*PixGrid(260 + 280 * k, 360, 70, (0, 1), (0, 1), pix=pat, fill='#1f2937', num=False)[0],
                                             T(0, f'level {k}', x=280 + 280 * k, y=550, size=28, color='black'))],
     T(9, 'n × n grid -> [h:n² + 1 levels]:  2 × 2 -> 5,  3 × 3 -> 10', size=34, color='black'))
beat(p, '''The cost is resolution: a two by two grid makes the picture half as sharp in each direction. Also, patterns should be chosen to avoid lines and repeating artefacts, so dots are spread out symmetrically.''',
     T(11, 'Cost: [r:lower resolution];  choose patterns that avoid lines and artefacts', size=32, color='black'))

p = page('Ordered Dithering', 30)
B4 = bayer(4)
def dith(level): return [[1 if level > B4[i][j] else 0 for j in range(4)] for i in range(4)]
beat(p, '''Dithering shows greys without losing resolution: each pixel stays one pixel. Ordered dithering uses a dither matrix of thresholds. The two by two matrix is zero, two, three, one. Larger ones are built from it; the four by four matrix is shown here.''',
     T(0, '[h:Dithering]: approximate greys at full resolution;  D₂ = [0 2; 3 1]', size=34, color='black'),
     *Mat(220, L(1) + 10, [[str(v) for v in r] for r in B4], cw=70, rh=56, size=30), T(0, 'D₄ =', x=150, y=L(3) + 30, size=30, color='black'))
beat(p, '''The rule: scale the intensity to the range zero to sixteen. For a pixel at x, y, look at the matrix entry at x mod four, y mod four. If the intensity is greater than that entry, turn the pixel on.
Example: a flat grey of half brightness, eight out of sixteen. Every entry less than eight turns on: exactly eight of the sixteen pixels, spread evenly.''',
     T(0, 'pixel on if  I > D₄(x mod 4, y mod 4)', x=700, y=L(2), size=32, color='red'),
     *PixGrid(700, 380, 60, (0, 3), (0, 3), pix=[(j, 3 - i) for i in range(4) for j in range(4) if dith(8)[i][j]], fill='#1f2937', num=False)[0],
     T(0, 'I = 8 (50%): 8 dots', x=720, y=660, size=28, color='black'),
     *PixGrid(1150, 380, 60, (0, 3), (0, 3), pix=[(j, 3 - i) for i in range(4) for j in range(4) if dith(4)[i][j]], fill='#1f2937', num=False)[0],
     T(0, 'I = 4 (25%): 4 dots', x=1170, y=660, size=28, color='black'))
beat(p, '''For a quarter brightness, four out of sixteen, only the entries zero to three turn on: four dots. As the grey changes smoothly, the number of dots changes smoothly too, and the dots stay well spread.''',
     T(13, 'More grey -> more dots, always spread evenly (no clumps)', size=32, color='green'))

p = page('Error Diffusion (Floyd-Steinberg)', 30)
fs_out, fs_steps = floyd(FS_I)
beat(p, '''Error diffusion gives even better results. Go through the pixels in order. Round each pixel to zero or one. The difference between the true value and the rounded value is the error, and we spread it to the neighbours we haven't visited yet. Floyd-Steinberg uses these weights: seven sixteenths to the right, and three, five and one sixteenths to the three pixels below.''',
     T(0, '[h:Error diffusion]: round each pixel; pass the error on to unvisited neighbours', size=34, color='black'),
     Tab(300, L(1) + 20, [130, 130, 130], 70, [['', '*', '7/16'], ['3/16', '5/16', '1/16']], color='blue', size=32, hdr=False, fills={(0, 1): 'pink'}),
     T(0, '* = current pixel', x=760, y=L(2) + 30, size=28, color='red'))
beat(p, f'''Example: two by two values, zero point four, zero point six; zero point seven, zero point two. The first pixel, zero point four, rounds to zero, with error zero point four. Seven sixteenths of it goes right: zero point six becomes zero point seven seven five. Five sixteenths goes below, and one sixteenth diagonally.
Zero point seven seven five rounds to one, with error minus zero point two two five, which is spread below. And so on. The final output is zero, one; one, zero. Two dots out of four, matching the average brightness, about half.''',
     T(5, 'Input [0.4 0.6; 0.7 0.2]', size=32, color='red'),
     Tab(180, L(6), [170, 170, 170, 170], 50, [['pixel', 'value', 'output', 'error']] + [[f'({i},{j})', f'{v:g}', o, f'{e:g}'] for i, j, v, o, e in fs_steps], color='blue', size=29),
     T(12, f'Output [{fs_out[0][0]} {fs_out[0][1]}; {fs_out[1][0]} {fs_out[1][1]}]: 2 of 4 dots on (average ≈ 0.5)', size=32, color='black'))
beat(p, '''There's also random dithering, which adds random noise before rounding. It's simple, but looks grainy. Ordered dithering and error diffusion are the ones to know for the exam.''',
     T(14, 'Random (noise) dithering: simple but grainy', size=30, color='green'))

# ===================================================================================== CH 31: LIGHT & CHROMATICITY
p = chapter(31, 'Chapter thirty-one. Properties of light, standard primaries, and the chromaticity diagram.')

p = page('Properties of Light', 31)
SPEC = [('400', '#7b00d6'), ('450', '#0046ff'), ('490', '#00b7ff'), ('520', '#2bff00'), ('570', '#e6ff00'), ('590', '#ffb000'), ('620', '#ff4b00'), ('700', '#c80000')]
beat(p, '''Light is electromagnetic energy. Our eyes see only a small band of wavelengths, from about four hundred nanometres, violet, to about seven hundred nanometres, red. Each wavelength has a frequency, f equals c over lambda.''',
     T(0, 'Visible light: about [h:400 nm (violet) to 700 nm (red)];   f = c / λ', size=34, color='black'),
     *[x for k, (w, c) in enumerate(SPEC) for x in (Swatch(260 + 170 * k, 330, 170, 90, c), T(0, w, x=300 + 170 * k, y=460, size=28, color='black'))],
     T(0, 'nm', x=1640, y=460, size=26, color='grey'))
beat(p, '''We describe a colour with three properties. Hue is the dominant wavelength: is it red, green or blue? Brightness is the total light energy: how much light. Saturation, or purity, is how pure the colour is, how far from white: a pale pink is less saturated than a deep red. Hue and saturation together are called chromaticity.''',
     *Bul(7, '[h:Hue]: the dominant wavelength (which colour)', size=32), *Bul(8, '[h:Brightness]: total light energy (how much light)', size=32),
     *Bul(9, '[h:Saturation (purity)]: how pure, how far from white', size=32), *Bul(10, '[h:Chromaticity] = hue + saturation', size=32),
     Swatch(1300, L(8) - 30, 140, 90, '#c62828'), Swatch(1460, L(8) - 30, 140, 90, '#f4b6b6'),
     T(0, 'saturated', x=1300, y=L(10), size=26, color='black'), T(0, 'pale (low sat.)', x=1460, y=L(10), size=26, color='black'))

p = page('Standard Primaries: CIE XYZ', 31)
cx_, cy_, cz_ = chroma(.4, .3, .3)
beat(p, '''Can three real coloured lights, like red, green and blue, make every colour we can see by adding them? No. Some colours would need a negative amount of one primary. So in 1931, the C I E, the International Commission on Illumination, defined three imaginary standard primaries: X, Y and Z.
Every visible colour is a positive mix of them. The Y primary was chosen to match brightness, or luminance.''',
     T(0, 'Real R, G, B cannot make every colour (some need [r:negative] amounts)', size=33, color='black'),
     T(1, 'CIE (1931): imaginary primaries [h:X, Y, Z];  every colour = positive mix;  Y = luminance', size=32, color='black'))
beat(p, f'''To describe just the colour, without brightness, we normalise. x equals X over X plus Y plus Z. y equals Y over X plus Y plus Z. And z equals one minus x minus y, so we only need x and y. These are the chromaticity coordinates.
Example: X is zero point four, Y and Z are zero point three. The sum is one, so x is zero point four and y is zero point three. If X, Y and Z are equal, x and y are both one third: that's white.''',
     T(3, '[h:x = X / (X + Y + Z),   y = Y / (X + Y + Z)],   z = 1 - x - y', size=36, color='black'),
     T(4, f'X = 0.4, Y = 0.3, Z = 0.3:  x = {cx_}, y = {cy_}', x=220, size=32),
     T(5, 'X = Y = Z  ->  x = y = 1/3  (white)', x=220, size=32))

p = page('The Chromaticity Diagram', 31)
LOCUS = [(380, .1741, .0050), (460, .1440, .0297), (470, .1241, .0578), (480, .0913, .1327), (490, .0454, .2950), (500, .0082, .5384), (510, .0139, .7502),
         (520, .0743, .8338), (530, .1547, .8059), (540, .2296, .7543), (550, .3016, .6923), (560, .3731, .6245), (570, .4441, .5547), (580, .5125, .4866),
         (590, .5752, .4242), (600, .6270, .3725), (620, .6915, .3083), (700, .7347, .2653)]
fX = mapper(1000, 960, 900)
beat(p, '''Plot every visible colour by its x and y, and we get the chromaticity diagram, this horseshoe shape. The pure spectral colours lie on the curved edge, labelled with their wavelengths. The straight line along the bottom is the line of purples, which are not in the spectrum. Inside are all the mixed colours, and white, the point C, is near the middle.''',
     *Axes(fX, (0, .85), (0, .92), ticks=False), Poly([fX(x, y) for _, x, y in LOCUS], 'black', 4), Ln([fX(*LOCUS[0][1:]), fX(*LOCUS[-1][1:])], 'black', 3, ),
     *[T(0, str(w), x=fX(x, y)[0] + (-62 if x < .2 else 10), y=fX(x, y)[1] + 8, size=22, color='grey') for w, x, y in LOCUS if w in (460, 480, 500, 520, 540, 560, 580, 600, 700)],
     Ell(fX(.310, .316)[0] - 9, fX(.310, .316)[1] - 9, 18, 18, None, 'black', fill='#ffffff'), T(0, 'C (white)', x=fX(.31, .316)[0] + 14, y=fX(.31, .316)[1] + 8, size=24, color='black'),
     T(0, 'line of purples', x=fX(.4, .1)[0], y=fX(.4, .1)[1] + 20, size=24, color='grey'),
     T(0, 'x', x=fX(.85, 0)[0] + 8, y=fX(.85, 0)[1] + 8, size=26, color='grey'), T(0, 'y', x=fX(0, .92)[0] - 30, y=fX(0, .92)[1], size=26, color='grey'))
beat(p, '''What is it used for? First, colour gamuts: three primaries, like a monitor's red, green and blue, form a triangle, and they can only make the colours inside it. Second, complementary colours: two colours on a straight line through C mix to give white.
Third, dominant wavelength: draw a line from C through a colour to the edge, and the edge point gives its hue. The colour's distance from C, compared with the edge, gives its purity.''',
     Poly([fX(.64, .33), fX(.30, .60), fX(.15, .06), fX(.64, .33)], 'red', 3), T(0, 'RGB monitor gamut', x=fX(.45, .45)[0] + 20, y=fX(.45, .45)[1], size=24, color='red'),
     T(0, 'Uses:', x=180, y=L(1), size=32, color='red'),
     *[T(0, s, x=180, y=L(2 + k), size=28, color='black') for k, s in enumerate(['1. compare colour [h:gamuts]', '   (triangle of primaries)',
                                                                                 '2. [h:complementary] colours:', '   line through C', '3. [h:dominant wavelength]', '   and purity'])],
     Stamp(330, L(10), '10 MARKS', rot=-6))

# ===================================================================================== CH 32: COLOUR MODELS
p = chapter(32)

p = page('Intuitive Colour Concepts', 32)
beat(p, '''Artists think about colour in a simple way. Start with a pure colour. Add white to get a tint, which is lighter. Add black to get a shade, which is darker. Add both white and black, which is grey, to get a tone.
This intuitive idea is the basis of the H S V and H L S models, which we'll see in a moment.''',
     T(0, 'pure colour + white = [h:tint]  ·  + black = [h:shade]  ·  + grey = [h:tone]', size=34, color='black'),
     Swatch(300, 360, 180, 120, '#e53935', 'pure', 26), Swatch(560, 360, 180, 120, '#f4a3a1', 'tint', 26),
     Swatch(820, 360, 180, 120, '#7a1d1b', 'shade', 26), Swatch(1080, 360, 180, 120, '#b06a68', 'tone', 26))

p = page('RGB and CMY Models', 32)
beat(p, '''The R G B model is additive: we add red, green and blue light. It's used by monitors and phones. It's a unit cube: black at zero, zero, zero, white at one, one, one, and greys along the diagonal between them. Red, green and blue are at three corners, and cyan, magenta and yellow at three others.''',
     T(0, '[h:RGB]: additive (light), unit cube;  black (0,0,0), white (1,1,1), greys on the diagonal', size=32, color='black'),
     *[Swatch(220 + 150 * k, 330, 130, 90, c, n, 22) for k, (c, n) in enumerate([('#000000', ''), ('#ff0000', ''), ('#00ff00', ''), ('#0000ff', ''),
                                                                                    ('#00ffff', ''), ('#ff00ff', ''), ('#ffff00', ''), ('#ffffff', '')])],
     *[T(0, s, x=225 + 150 * k, y=460, size=22, color='black') for k, s in enumerate(['black', 'red', 'green', 'blue', 'cyan', 'magenta', 'yellow', 'white'])],
     *[T(0, s, x=225 + 150 * k, y=490, size=20, color='grey') for k, s in enumerate(['(0,0,0)', '(1,0,0)', '(0,1,0)', '(0,0,1)', '(0,1,1)', '(1,0,1)', '(1,1,0)', '(1,1,1)'])])
beat(p, '''The C M Y model is subtractive, for printing on paper. Cyan, magenta and yellow inks each absorb, or subtract, one colour from white light. Cyan absorbs red, magenta absorbs green, and yellow absorbs blue. So C equals one minus R, M equals one minus G, and Y equals one minus B.
Example: the orange R G B one, half, zero becomes C M Y zero, half, one.''',
     T(8, '[h:CMY]: subtractive (inks on paper):  C = 1 - R,  M = 1 - G,  Y = 1 - B', size=34, color='black'),
     T(9, 'orange RGB (1, 0.5, 0)  ->  CMY (0, 0.5, 1)', x=220, size=32), Swatch(1000, L(9) - 40, 100, 60, '#ff8000'))
beat(p, '''Printers also use black ink, because mixing all three inks gives a muddy dark brown, and black ink is cheaper. That's the C M Y K model: K is the minimum of C, M and Y, and it's subtracted from each.''',
     T(11, '[h:CMYK]: K = min(C, M, Y);  C\' = C - K, M\' = M - K, Y\' = Y - K   (real black, less ink)', size=31, color='black'))

p = page('YIQ Model', 32)
yr, yi, yq = rgb2yiq(1, 0, 0); y2 = rgb2yiq(.8, .4, .2)
beat(p, '''The Y I Q model was used for American NTSC colour television. Y is the luminance, the brightness. I and Q carry the colour information, called chrominance. Old black and white TVs simply used the Y signal alone, so the same broadcast worked on both kinds of TV.''',
     T(0, '[h:Y] = luminance (brightness);  [h:I, Q] = chrominance (colour);  B/W TVs use only Y', size=33, color='black'))
beat(p, '''Converting from R G B: Y equals zero point two nine nine R plus zero point five eight seven G plus zero point one one four B. I equals zero point five nine six R minus zero point two seven five G minus zero point three two one B. Q equals zero point two one two R minus zero point five two eight G plus zero point three one one B.
Green has the biggest share of Y, because our eyes are most sensitive to green.''',
     T(2, 'Y = 0.299R + 0.587G + 0.114B', x=220, size=36, color='black'),
     T(3, 'I = 0.596R - 0.275G - 0.321B', x=220, size=36, color='black'),
     T(4, 'Q = 0.212R - 0.528G + 0.311B', x=220, size=36, color='black'))
beat(p, f'''Example: pure red, one, zero, zero, gives Y zero point two nine nine, I zero point five nine six, Q zero point two one two: just the first column. And the colour zero point eight, zero point four, zero point two gives Y zero point four nine seven, I zero point three zero three, and Q zero point zero two one.
More bandwidth is given to Y, because our eyes notice brightness detail more than colour detail.''',
     T(6, f'red (1, 0, 0) -> Y = {yr}, I = {yi}, Q = {yq}', size=32, color='red'),
     T(7, f'(0.8, 0.4, 0.2) -> Y = {y2[0]}, I = {y2[1]}, Q = {y2[2]}', size=32, color='red'),
     T(9, 'Eyes notice brightness detail more -> [h:more bandwidth for Y]', size=32, color='green'))

p = page('HSV Model', 32)
h_, s_, v_ = rgb2hsv(.8, .4, .2)
HUES = [(0, '#ff0000', 'red'), (60, '#ffff00', 'yellow'), (120, '#00ff00', 'green'), (180, '#00ffff', 'cyan'), (240, '#0000ff', 'blue'), (300, '#ff00ff', 'magenta')]
beat(p, '''The H S V model matches how people choose colours. Hue is an angle around a circle, from zero to three sixty degrees: red at zero, yellow at sixty, green at one twenty, cyan at one eighty, blue at two forty, and magenta at three hundred. Saturation, from zero to one, is the purity. And value, from zero to one, is the brightness.
The shape is a hexcone: a six-sided cone with white and pure colours on the top face, and black at the tip.''',
     T(0, '[h:H] = hue angle 0-360°,  [h:S] = saturation 0-1,  [h:V] = value (brightness) 0-1', size=33, color='black'),
     *[x for k, (a, c, n) in enumerate(HUES) for x in (Ell(1460 + 180 * math.cos(math.radians(a)) - 32, 660 - 180 * math.sin(math.radians(a)) - 32, 64, 64, None, 'black', fill=c),
                                                     T(0, f'{n} {a}°', x=1460 + 270 * math.cos(math.radians(a)) - 50, y=660 - 260 * math.sin(math.radians(a)) + 8, size=22, color='black'))],
     Ell(1460 - 18, 660 - 18, 36, 36, None, 'black', fill='#ffffff'), T(0, 'S = 0 (white)', x=1400, y=720, size=22, color='grey'))
beat(p, f'''Converting R G B to H S V: V is the maximum of R, G and B. S is the maximum minus the minimum, divided by the maximum. For hue, if R is the maximum, H is sixty times G minus B, over max minus min.
Example: zero point eight, zero point four, zero point two. The max is zero point eight, the min zero point two. V is zero point eight. S is zero point six over zero point eight, zero point seven five. H is sixty times zero point two over zero point six, twenty degrees: an orange-red.''',
     T(2, 'V = max,   S = (max - min) / max', x=220, size=32, color='black'),
     T(3, 'H (R max) = 60 · (G - B) / (max - min)', x=220, size=28),
     T(4, 'G max: 120 + 60 · (B - R)/(max - min);  B max: 240 + 60 · (R - G)/(max - min)', x=220, size=24),
     T(5, 'RGB (0.8, 0.4, 0.2):  max = 0.8, min = 0.2', size=31, color='red'),
     T(6, f'V = {v_},  S = 0.6 / 0.8 = {s_},  H = 60 × 0.2 / 0.6 = [h:{h_:g}°]', x=220, size=31, color='black'),
     Swatch(220, L(7) + 10, 120, 70, '#cc6633'))

p = page('HLS Model', 32)
hh, ll, ss = rgb2hls(.8, .4, .2)
beat(p, '''The H L S model, from Tektronix, uses hue, lightness and saturation. Its shape is a double hexcone: white at the top tip, black at the bottom tip, and the pure colours around the middle, at lightness half. Hue is the same angle as in H S V.''',
     T(0, '[h:H] = hue,  [h:L] = lightness 0-1,  [h:S] = saturation;  double hexcone, pure colours at L = 0.5', size=32, color='black'),
     Ln([(1400, 300), (1240, 520), (1400, 740), (1560, 520), (1400, 300)], 'blue', 4), Ln([(1240, 520), (1560, 520)], 'blue', 3),
     T(0, 'white (L = 1)', x=1330, y=280, size=24, color='black'), T(0, 'black (L = 0)', x=1330, y=780, size=24, color='black'),
     T(0, 'pure colours (L = 0.5)', x=1580, y=528, size=24, color='red'))
beat(p, f'''Converting: L is the average of the max and the min. If L is at most half, S is max minus min over max plus min; otherwise, it's max minus min over two minus max minus min. H is the same as in H S V.
For zero point eight, zero point four, zero point two: L is one over two, zero point five. S is zero point six over one, zero point six. And H is twenty degrees.''',
     T(2, 'L = (max + min) / 2', x=220, size=32, color='black'),
     T(3, 'S = (max - min)/(max + min) if L ≤ 0.5,   else (max - min)/(2 - max - min)', x=220, size=30, color='black'),
     T(5, f'RGB (0.8, 0.4, 0.2):  L = (0.8 + 0.2)/2 = {ll},  S = 0.6/1.0 = {ss},  H = [h:{hh:g}°]', size=31, color='black'))

p = page('Colour Selection', 32)
beat(p, '''Finally, colour selection: how to choose colours in a design. Use only a few colours. Keep strong contrast between text and background. Use colours with consistent meanings, like red for errors and green for success. Avoid thin blue text on dark backgrounds, because our eyes see fine blue detail poorly. And remember colour-blind users, so don't rely on colour alone.
Users usually pick colours in H S V or H L S, which are intuitive, and the program converts them to R G B for the screen.''',
     *Bul(0, 'use [h:few] colours;  strong contrast between text and background', size=31),
     *Bul(1, 'consistent meanings (red = error, green = success)', size=31),
     *Bul(2, 'avoid fine blue detail; think of colour-blind users', size=31),
     *Bul(3, 'pick in HSV / HLS (intuitive), convert to RGB for display', size=31))
beat(p, '''And the summary table of all the colour models.''',
     Tab(180, L(5), [260, 420, 860], 58, [['Model', 'Type', 'Used for'], ['RGB', 'additive, cube', 'monitors, phones, cameras'], ['CMY / CMYK', 'subtractive', 'printers'],
                                         ['YIQ', 'luminance + chrominance', 'NTSC TV broadcast'], ['HSV', 'hexcone', 'colour pickers (hue, saturation, value)'],
                                         ['HLS', 'double hexcone', 'colour pickers (hue, lightness, saturation)']], color='blue', size=30),
     Stamp(1550, L(12), 'MOST ASKED', rot=-6))
