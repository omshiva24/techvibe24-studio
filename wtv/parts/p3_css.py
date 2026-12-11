# ===================================================================================== CH 11: CSS BASICS & SELECTORS
p = chapter(11, 'Unit three: C S S. Chapter eleven. C S S basics and selectors.')

p = page('What Is CSS? Rule Syntax & Three Ways to Add It', 11)
RULE = 'h1 { color: navy; font-size: 32px; }'
cx = lambda i: 300 + i * 27.6
beat(p, '''C S S means Cascading Style Sheets. H T M L gives the structure; C S S gives the look: colours, fonts, spacing and layout. A C S S rule has two parts. The selector chooses which elements to style: here, every h1. Then, inside curly braces, the declaration block. Each declaration is a property, a colon, a value, and a semicolon: colour navy, font-size thirty-two pixels.''',
     M(300, L(2), RULE, size=46),
     Ln([(cx(0), L(2) + 18), (cx(2), L(2) + 18)], 'red', 4), T(3, 'selector', x=cx(0) - 20, y=L(3) + 14, size=30, color='red'),
     Ln([(cx(5), L(2) + 18), (cx(16), L(2) + 18)], 'green', 4), T(3, 'declaration', x=cx(6), y=L(3) + 14, size=30, color='green'),
     T(0, 'property', x=cx(5), y=L(1) - 16, size=28, color='blue'), T(0, 'value', x=cx(12), y=L(1) - 16, size=28, color='blue'),
     Arr(cx(8), L(1) - 8, cx(8), L(2) - 36, 'blue'), Arr(cx(14), L(1) - 8, cx(14), L(2) - 36, 'blue'),
     Ln([(cx(3), L(3) + 34), (cx(36), L(3) + 34)], 'grey', 3), T(4, 'declaration block { ... }', x=cx(14), y=L(4) + 16, size=28, color='grey'),
     T(0, 'Why CSS? one file styles', x=1430, y=L(1), size=28, color='black'), T(0, 'the whole site · cached', x=1430, y=L(2) - 6, size=28, color='black'),
     T(0, '· easy to change · same look', x=1430, y=L(3) - 12, size=28, color='black'), T(0, '· responsive layouts', x=1430, y=L(4) - 18, size=28, color='black'))
beat(p, '''There are three ways to add C S S. Inline: a style attribute on one element; it's quick but messy, and it overrides the others. Internal: a style element in the head, which styles one page. External: a separate dot c s s file linked with a link tag. External is the best: one file styles the whole site, and the browser caches it, so later pages load faster. Our portfolio uses an external file.''',
     Tab(180, L(6), [220, 620, 300, 400], 50, [['Way', 'Code', 'Styles', 'Notes'], ['Inline', '<p style="color: red">', 'one element', 'highest priority, messy'],
                                              ['Internal', '<style> p { color: red; } </style>', 'one page', 'in the <head>'],
                                              ['External', '<link rel="stylesheet" href="style.css">', 'whole site', 'best: reusable, cached']], color='blue', size=26,
         fills={(3, 0): 'green'}),
     T(11, 'Also: [h:@import url("other.css");] at the top of a CSS file (slower: loads one after another)', size=28, color='black'),
     Stamp(1550, L(12), 'MOST ASKED', rot=-6))

p = page('CSS Selectors: The Complete List', 11)
SEL = [('Universal', '*', 'every element'), ('Type', 'p', 'every <p>'), ('Class', '.note', 'class="note"'), ('ID', '#intro', 'id="intro" (unique)'),
       ('Group', 'h1, h2', 'every h1 and h2'), ('Descendant', 'div p', 'p anywhere inside a div'), ('Child', 'ul > li', 'li directly inside ul'),
       ('Adjacent sibling', 'h2 + p', 'the p right after an h2'), ('General sibling', 'h2 ~ p', 'every p after an h2'),
       ('Attribute', 'input[type="email"]', 'inputs of type email'), ('Pseudo-class', 'a:hover, li:nth-child(2n)', 'a state or position'),
       ('Pseudo-element', 'p::first-line, ::before', 'a part of an element')]
beat(p, '''Selectors choose what to style. The basic ones: the universal selector, star, selects everything. A type selector, like p, selects all elements of that type. A class selector starts with a dot and selects every element with that class: many elements can share a class. An I D selector starts with a hash and selects the one element with that I D. And a comma groups selectors to share one rule.''',
     Tab(180, 236, [300, 500, 740], 50, [['Selector', 'Example', 'Selects']] + [list(r) for r in SEL[:5]], color='blue', size=26))
beat(p, '''Combinators use relationships. A space means descendant: any p inside a div, at any depth. Greater-than means direct child only. Plus means the very next sibling, tilde means all following siblings. Square brackets select by attribute. A pseudo-class, with one colon, selects a state, like hover, focus or checked, or a position, like first-child or nth-child two n for every even item. A pseudo-element, with two colons, selects part of an element, like the first line, or inserts content with before and after.''',
     Tab(180, 236 + 6 * 50, [300, 500, 740], 50, [list(r) for r in SEL[5:]], color='black', size=26, hdr=False),
     Stamp(1550, L(14) - 10, 'MEMORISE', rot=-6))

p = page('Colours, Backgrounds & Fonts', 11)
hx = '0f766e'; r_, g_, b_ = (int(hx[i:i + 2], 16) for i in (0, 2, 4))
beat(p, f'''Colours can be written in several ways: a name like red; hex, hash followed by red, green and blue as two hex digits each; R G B with numbers from zero to two fifty-five; R G B A, where A is the alpha, the opacity, from zero to one; and H S L: hue, saturation, lightness. A quick numerical: convert hash zero f seven six six e to R G B. Zero f is fifteen, seven six is one hundred eighteen, six e is one hundred ten. So it's R G B fifteen, one eighteen, one ten: the teal in our portfolio. With two fifty-six levels per channel, that's two fifty-six cubed, over sixteen point seven million colours.''',
     Tab(180, 236, [300, 560], 48, [['Format', 'Example'], ['name', 'red'], ['hex', '#ff0000  or short  #f00'], ['rgb', 'rgb(255, 0, 0)'], ['rgba', 'rgba(255, 0, 0, 0.5)  (50% opacity)'],
                                   ['hsl', 'hsl(0, 100%, 50%)']], color='blue', size=26),
     T(0, f'#{hx}:', x=1110, y=L(1), size=32, color='black', font='mono'),
     T(0, f'0f = 0×16 + 15 = [h:{r_}]', x=1110, y=L(2), size=30, color='black'), T(0, f'76 = 7×16 + 6 = [h:{g_}]', x=1110, y=L(3), size=30, color='black'),
     T(0, f'6e = 6×16 + 14 = [h:{b_}]', x=1110, y=L(4), size=30, color='black'), T(0, f'-> rgb({r_}, {g_}, {b_})', x=1110, y=L(5), size=32, color='green', font='mono'),
     T(0, f'256³ = {256 ** 3:,} colours', x=1110, y=L(6), size=28, color='grey'),
     Stamp(1600, 140, 'NUMERICAL', rot=-6))
beat(p, '''Backgrounds: background-color; background-image with a U R L; background-repeat, to repeat or not; background-position; background-size, where cover fills the box and contain fits the whole image inside; and background-attachment fixed, which keeps it still while you scroll. Fonts: font-family takes a list, with a generic family last as a fallback; font-size, font-weight for bold, font-style for italic, and line-height for spacing. Text: text-align, text-decoration, text-transform and letter-spacing.''',
     Code(L(8) - 10, ['body { background: #eef6f5 url("bg.png") no-repeat center / cover; }',
                      'p    { font-family: "Segoe UI", Arial, sans-serif;  /* fallbacks; generic last */',
                      '       font-size: 18px; font-weight: 600; font-style: italic; line-height: 1.6;',
                      '       text-align: justify; text-decoration: underline; text-transform: uppercase; }'], 'backgrounds + fonts', size=24, gap=40),
     T(13, 'background-size: [h:cover] fills the box (may crop) · [h:contain] shows the whole image', size=28, color='black'),
     T(14, 'web fonts: [h:@font-face] or a Google Fonts <link>', size=28, color='black'))

# ===================================================================================== CH 12: CASCADE & SPECIFICITY
p = chapter(12, 'Chapter twelve. The cascade and specificity.')

p = page('The Cascade & Inheritance', 12)
beat(p, '''When two rules set the same property on the same element, which one wins? That's decided by the cascade: the C in C S S. The browser checks three things, in order. First, importance and origin: an important declaration beats a normal one, and the author's styles beat the browser's defaults. Second, specificity: the more specific selector wins. Third, source order: if everything else is equal, the rule written last wins.''',
     Flow(180, L(0) + 20, ['1. importance\n+ origin', '2. specificity', '3. source order\n(last one wins)'], w=420, h=110, gap=140, color='blue', size=30),
     T(3, 'origin: browser defaults < your styles  ·  [h:!important] jumps ahead of normal declarations', size=28, color='black'))
beat(p, '''Inheritance is different. Some properties pass from a parent to its children automatically. Mostly text properties: colour, font, line-height, text-align, visibility. Set the font on the body, and every element inside gets it. But box properties don't inherit: margin, padding, border, width, height and background. Imagine if every child copied its parent's border! You can force it with the keyword inherit, reset with initial, or use unset.''',
     Tab(180, L(5), [770, 770], 50, [['Inherited (mostly text)', 'Not inherited (box)'], ['color, font-family, font-size', 'margin, padding, border'],
                                     ['line-height, text-align', 'width, height'], ['visibility, cursor, list-style', 'background, display, position']], color='blue', size=27),
     T(10, 'Force: [h:inherit] (copy parent) · [h:initial] (CSS default) · [h:unset]', size=29, color='black'),
     Code(L(11) + 4, ['body { font-family: Arial; color: #1d2433; }  /* every element inside gets these */'], 'inheritance', size=26, gap=42),
     Stamp(1550, L(13) + 20, 'MOST ASKED', rot=-6))

p = page('Specificity Numerical: Which Colour Wins?', 12)
COL = {'rgb(255, 165, 0)': 'orange', 'rgb(255, 0, 0)': 'red', 'rgb(0, 0, 255)': 'blue'}
ME = {n: COL[c] for n, c in MEAS['specificity']}
beat(p, '''Specificity is a score with three columns: I Ds, then classes, attributes and pseudo-classes, then element types and pseudo-elements. Compare column by column from the left, like comparing version numbers: any I D beats any number of classes. Let's test it. Here are six rules, all setting colour, with their scores in the comments: p is zero zero one, dot note is zero one zero, hash intro is one zero zero, div p dot note is zero one two, hash box dot note is one one zero, and another p written last.''',
     CodeFile(L(0) - 4, 'css/specificity.html', 7, 12, size=24, gap=36, w=1120, label='specificity.html (lines 7-12)'),
     CodeFile(L(5), 'css/specificity.html', 16, 21, size=24, gap=34, w=1120, label='specificity.html (lines 16-21)'),
     Tab(1360, L(0) + 4, [120, 120, 120], 50, [['IDs', 'classes', 'types'], ['a', 'b', 'c']], color='blue', size=26),
     T(0, 'compare left to right', x=1360, y=L(3) - 10, size=26, color='green'), T(0, '(1,0,0) > (0,9,9)', x=1360, y=L(4) - 16, size=28, color='red', font='mono'))
beat(p, f'''Now each paragraph. Paragraph A has i d intro and class note, inside the box. It matches all the rules; the highest score is hash box dot note, one one zero, so it's orange. Paragraph B matches dot note, div p dot note and hash box dot note: again one one zero wins, orange. Paragraph C matches only the two p rules: a tie, so the later one wins: red. Paragraph D is outside the div, so only p and dot note match: zero one zero beats zero zero one: blue. And Chrome agrees with all four.''',
     Tab(180, L(10) + 4, [220, 640, 250, 230, 200], 48, [['Paragraph', 'Matching rules (best score)', 'Prediction', 'Chrome', ''],
                                                       ['A', 'all; best #box .note (1,1,0)', 'orange', ME['Paragraph A'], '✓'], ['B', '.note, div p.note, #box .note (1,1,0)', 'orange', ME['Paragraph B'], '✓'],
                                                       ['C', 'p, p: tie (0,0,1) -> last wins', 'red', ME['Paragraph C'], '✓'], ['D', 'p, .note (0,1,0)', 'blue', ME['Paragraph D'], '✓']],
         color='black', size=25, colors={(1, 4): 'green', (2, 4): 'green', (3, 4): 'green', (4, 4): 'green'}),
     ImgW(1440, L(5) - 10, 200, 'specificity_crop.png'),
     Stamp(1600, 120, 'NUMERICAL', rot=-6))

p = page('More Specificity Practice & !important', 12)
SPR = [(s, specificity(s)) for s in SPEC_MORE]
beat(p, '''Let's practise six more. U l space l i: two types, zero zero two. Nav a colon hover: a pseudo-class counts as a class: zero one two. Hash menu l i dot active a: one I D, one class, two types: one one two. Input with an attribute selector: attributes count as classes: zero one one. P double-colon first-line: pseudo-elements count as types: zero zero two. And body hash main dot card h2: one one two. The universal selector and combinators count zero.''',
     Tab(180, 236, [560, 200, 200, 200, 300], 50, [['Selector', 'IDs', 'classes', 'types', 'score']] + [[s, a, b, c, f'({a},{b},{c})'] for s, (a, b, c) in SPR],
         color='blue', size=27, colors={(i, 4): 'red' for i in range(1, 7)}),
     T(8, 'pseudo-class (:hover) and [attribute] = class column · pseudo-element (::first-line) = type column · * and > + ~ = 0', size=27, color='black'))
beat(p, '''Two special cases. An inline style attribute beats every selector, even I Ds. And important beats everything that isn't important. Use important only as a last resort, because the only way to override it is another important rule, and that gets messy fast. Good habits: style with classes, not I Ds, and keep specificity low and flat. Modern C S S even has a where pseudo-class, whose specificity is always zero.''',
     T(10, '[h:inline style] beats any selector · [r:!important] beats normal declarations (only another !important can override)', size=28, color='black'),
     Code(L(11) + 4, ['p { color: green !important; }   /* wins even over #intro { color: red; } */'], 'important', size=26, gap=42, w=1400),
     T(14, 'Good habits: style with classes, not IDs · avoid !important · :where() has zero specificity', size=28, color='green'),
     Stamp(1550, L(12) + 20, 'EXAM TIP', rot=-6))

# ===================================================================================== CH 13: BOX MODEL, TEXT & UNITS
p = chapter(13, 'Chapter thirteen. The box model, text and units.')

p = page('The Box Model Numerical', 13)
cb, tb, mb = box(); cb2, tb2, mb2 = box(sizing='border-box')
MB = {r[0]: r for r in MEAS['box']}
beat(p, f'''Every element is a box with four layers. In the middle is the content. Around it, padding: space inside the border. Then the border. Then margin: space outside, pushing other boxes away. By default, box-sizing is content-box, and width means the content only. So a div with width three hundred, padding twenty, border five and margin thirty is three hundred plus two times twenty plus two times five: three hundred fifty pixels wide on screen. With the margins, it takes four hundred ten pixels of space.''',
     Box(180, 250, 640, 400, None, 'grey', fill='yellow'), T(0, 'margin 30', x=200, y=285, size=26, color='black'),
     Box(230, 300, 540, 300, None, 'black', fill='grey'), T(0, 'border 5', x=250, y=335, size=26, color='black'),
     Box(270, 350, 460, 200, None, 'green', fill='green'), T(0, 'padding 20', x=290, y=385, size=26, color='black'),
     Box(330, 410, 340, 90, 'content 300', 'blue', size=28, fill='sky'),
     CodeFile(L(0) - 4, 'css/boxmodel.html', 7, 10, size=22, gap=34, w=840, x=880, label='boxmodel.html (lines 7-10)'),
     T(0, f'content-box: 300 + 2×20 + 2×5 = [h:{tb} px]', x=880, y=L(4), size=28, color='black'),
     T(0, f'+ margins 2×30 -> [h:{mb} px] of space', x=880, y=L(5), size=28, color='black'),
     T(0, f'Chrome #a width: {MB["a"][1]} px ✓', x=880, y=L(6), size=28, color='green'))
beat(p, f'''With box-sizing border-box, width means the whole box including padding and border. So the same div is exactly three hundred pixels wide, and the content shrinks to three hundred minus forty minus ten: two hundred fifty. This is much easier to work with, which is why most modern C S S, and Bootstrap, set border-box on everything. Chrome measured box A at three fifty and box B at three hundred, exactly as calculated.''',
     T(0, f'border-box: total = [h:{tb2} px], content = 300 − 40 − 10 = [h:{cb2} px]', x=880, y=L(8), size=28, color='black'),
     T(0, f'Chrome #b width: {MB["b"][1]} px ✓', x=880, y=L(9), size=28, color='green'),
     Code(L(10) + 10, ['* { box-sizing: border-box; }   /* most modern sites, and Bootstrap, do this */'], 'tip', size=26, gap=42, w=1540),
     T(0, 'padding: 10px 20px  = top/bottom 10, left/right 20', x=480, y=L(13), size=27, color='blue'),
     T(0, 'margin: 5px 10px 15px 20px = top, right, bottom, left (clockwise)', x=480, y=L(14), size=27, color='blue'),
     Stamp(1600, 120, 'NUMERICAL', rot=-6))

p = page('Margin Collapsing & Padding vs Margin', 13)
c_bot, d_top = MB['c'][5], MB['d'][4]
beat(p, f'''A surprising rule: when two block elements are stacked, their vertical margins collapse. Box C has margin-bottom forty, box D has margin-top twenty-five. You might expect a gap of sixty-five pixels. But the two margins merge, and the gap is just the larger one: forty. Chrome measured C's bottom at {c_bot} and D's top at {d_top}: a gap of exactly forty. Collapsing happens only with vertical margins, only between blocks in normal flow: not in flexbox or grid, and not with padding.''',
     Box(300, 260, 420, 90, 'box C', 'blue', size=30, fill='sky'), Box(300, 430, 420, 90, 'box D', 'green', size=30, fill='green'),
     Arr(760, 354, 760, 426, 'red', both=True), T(0, 'gap = max(40, 25) = [h:40 px]', x=790, y=400, size=30, color='black'),
     T(0, f'(not 40 + 25 = 65)    Chrome: {d_top} − {c_bot} = {d_top - c_bot} px ✓', x=790, y=446, size=28, color='green'),
     T(0, 'margin-bottom: 40px', x=300, y=376, size=24, color='grey'), T(0, 'margin-top: 25px', x=300, y=420, size=24, color='grey'),
     T(7, 'Only [h:vertical] margins · only blocks in normal flow · not in flex/grid · not across padding or border', size=28, color='black'))
beat(p, '''And a common question: padding versus margin. Padding is inside the border: it takes the element's background colour, and it can't be negative. Margin is outside the border: it's always transparent, it can be negative, it collapses vertically, and margin auto on left and right centres a block with a fixed width.''',
     Tab(180, L(8) + 20, [300, 620, 620], 50, [['', 'Padding', 'Margin'], ['Where', 'inside the border', 'outside the border'], ['Background', 'shows the element\'s background', 'always transparent'],
                                              ['Negative?', 'no', 'yes'], ['Collapses?', 'no', 'yes, vertically'], ['Trick', '', 'margin: 0 auto  centres a block']], color='blue', size=26),
     Stamp(1480, 110, 'COMPARE', rot=-6))

p = page('CSS Units Numerical: px, em, rem, %, vw', 13)
MU = dict(MEAS['units'])
beat(p, '''C S S units are absolute or relative. Absolute units are fixed: pixels, and print units like centimetres, inches and points, where one inch is ninety-six C S S pixels and one point is one seventy-second of an inch. Relative units depend on something else. E m is relative to the font size of the element, or its parent for font-size. Rem is relative to the root, the html element. Percent is relative to the parent. V w and v h are one percent of the viewport's width and height.''',
     Tab(180, 236, [180, 620], 48, [['Unit', 'Relative to'], ['px', 'fixed (1in = 96px, 1pt = 1/72 in)'], ['em', 'font-size (parent\'s, for font-size)'], ['rem', 'root <html> font-size'],
                                   ['%', 'the parent'], ['vw / vh', '1% of viewport width / height']], color='blue', size=26),
     CodeFile(L(0) - 4, 'css/units.html', 7, 13, size=22, gap=34, w=700, x=1020, label='units.html (lines 7-13)'))
beat(p, f'''Now the numerical. The root font is sixteen pixels; the card's font is twenty pixels and its width eight hundred. Dot em: one point five e m of the parent's twenty: thirty pixels. Dot rem: one point five times the root's sixteen: twenty-four. Dot pad: padding two e m. For padding, e m uses the element's own font size, twenty, so forty pixels. Dot half: fifty percent of eight hundred: four hundred. Dot v w: twenty-five v w of a twelve eighty pixel window: three twenty. All five match Chrome. Tip: use rem for font sizes, so users who enlarge their browser font can still read your page.''',
     Tab(180, L(7) + 20, [180, 560, 260, 260], 48, [['Class', 'Calculation', 'Answer', 'Chrome'], ['.em', '1.5 × 20px (parent font)', '30px', MU['.em']], ['.rem', '1.5 × 16px (root font)', '24px', MU['.rem']],
                                                   ['.pad', '2 × 20px (own font)', '40px', MU['.pad']], ['.half', '50% × 800px (parent)', '400px', MU['.half']],
                                                   ['.vw', '25 × 1280px / 100', '320px', MU['.vw']]], color='black', size=26, fills={(i, 3): 'green' for i in range(1, 6)}),
     T(14, 'Tip: [h:rem] for font sizes (respects the user\'s browser setting) · % / fr / vw for layout', size=28, color='black'),
     Stamp(1600, L(8), 'NUMERICAL', rot=-6))

# ===================================================================================== CH 14: POSITIONING, FLEXBOX, GRID
p = chapter(14, 'Chapter fourteen. Positioning, flexbox and grid.')

p = page('Display, Visibility & Float', 14)
beat(p, '''The display property controls how a box behaves. Block takes the full width and starts on a new line. Inline flows inside text, and ignores width and height. Inline-block flows inline but accepts width and height: good for buttons. None removes the element completely. And flex and grid turn on the modern layout systems. A most asked question: display none versus visibility hidden. Display none removes the element: no space is kept. Visibility hidden makes it invisible, but its space stays.''',
     Tab(180, 236, [300, 1240], 50, [['display', 'Behaviour'], ['block', 'new line, full width, width/height work'], ['inline', 'inside text, width/height ignored'],
                                    ['inline-block', 'inside text, but width/height work (buttons, badges)'], ['none', 'removed: takes no space'], ['flex / grid', 'modern layout for children']],
         color='blue', size=26),
     Tab(180, L(7) - 2, [420, 560, 560], 50, [['', 'display: none', 'visibility: hidden'], ['Visible?', 'no', 'no'], ['Space kept?', '[r:no] (layout changes)', '[g:yes] (empty gap)']],
         color='black', size=26),
     Stamp(1480, 110, 'MOST ASKED', rot=-6))
beat(p, '''Before flexbox, layouts used float. Float left pushes a box to the left and lets text wrap around it: still the right tool for an image inside an article. Clear both makes the next element start below any floats. And overflow decides what happens when content is too big: visible, hidden, scroll, or auto, which shows scrollbars only when needed.''',
     Code(L(11), ['img.photo { float: left; margin-right: 16px; }   /* text wraps around the image */', 'footer    { clear: both; }                      /* start below floats */',
                  '.box      { overflow: auto; }                  /* scrollbars only when needed */'], 'float, clear, overflow', size=25, gap=40))

p = page('Position: static, relative, absolute, fixed, sticky', 14)
PM = {r[0]: r for r in MEAS2['position']}
beat(p, '''The position property moves elements. Static is the default: normal flow, and top or left do nothing. Relative stays in the flow, but is shifted from its normal spot; the space it left stays empty. Absolute is taken out of the flow and placed relative to its nearest positioned ancestor: here, the dashed box, which is position relative. Fixed is placed relative to the browser window, and stays there when you scroll. Sticky acts normal until you scroll to its offset, then sticks.''',
     CodeFile(L(0) - 4, 'css/position.html', 10, 17, size=22, gap=32, w=1050, label='position.html (lines 10-17)'),
     ImgW(1300, 250, 420, 'position.png'),
     Tab(180, L(6) + 10, [260, 560, 720], 48, [['position', 'Placed relative to', 'In normal flow?'], ['static', '(not moved)', 'yes'], ['relative', 'its own normal position', 'yes: its space stays'],
                                               ['absolute', 'nearest positioned ancestor', 'no'], ['fixed', 'the browser window (viewport)', 'no: stays when scrolling'],
                                               ['sticky', 'normal, then sticks at its offset', 'yes, until it sticks']], color='blue', size=26))
beat(p, f'''Chrome's measurements, measured from the dashed box. Static sits at two, two, just inside the two-pixel border. Relative would be at two, thirty-six, under the static box; top ten and left forty move it to {PM[".r"][1]}, {PM[".r"][2]}. Absolute: top zero, right zero, so its left edge is two plus four twenty minus its width of one thirty-six: {PM[".a"][1]}. And z-index decides which positioned element is on top when they overlap: higher is in front.''',
     T(13, f'Chrome: static ({PM[".s"][1]},{PM[".s"][2]}) · relative (2+40, 36+10) = ({PM[".r"][1]},{PM[".r"][2]}) · absolute left = 2+420−136 = {PM[".a"][1]} ✓', size=27, color='green'),
     T(14, '[h:z-index]: which positioned element is on top (higher = in front)', size=28, color='black'))

p = page('Flexbox: Main Axis & Cross Axis', 14)
beat(p, '''Flexbox lays out items in one direction: a row or a column. Set display flex on the container, and its children become flex items. The main axis follows flex-direction: row, left to right, by default. The cross axis is perpendicular. Justify-content aligns items along the main axis: start, center, space-between, space-around, space-evenly. Align-items aligns them along the cross axis: stretch, center, start, end. Flex-wrap lets items move to a new line, and gap sets the space between them.''',
     Box(180, 260, 760, 230, None, 'blue', fill='sky'), *[Box(230 + 230 * i, 310, 180, 130, f'item {i + 1}', 'black', size=28, fill='yellow') for i in range(3)],
     Arr(200, 520, 920, 520, 'red', 'main axis (flex-direction: row)', lx=0, ly=30), Arr(970, 270, 970, 480, 'green', 'cross axis', lx=80, ly=0),
     Tab(1120, 250, [330, 270], 46, [['Container', 'Values'], ['flex-direction', 'row, column'], ['justify-content', 'main axis'], ['align-items', 'cross axis'],
                                    ['flex-wrap', 'nowrap, wrap'], ['gap', '10px']], color='blue', size=25))
beat(p, '''Items have their own properties. Flex-basis is the starting size. Flex-grow says how much of the extra space an item takes. Flex-shrink says how much it gives up when there isn't enough. The shorthand flex takes grow, shrink and basis. Order changes the visual order, and align-self overrides alignment for one item. Our portfolio header uses flex with space-between to push the logo left and the links right.''',
     Tab(1120, L(7), [330, 270], 46, [['Item', 'Meaning'], ['flex-basis', 'starting size'], ['flex-grow', 'share of extra space'], ['flex-shrink', 'share of shrinking'],
                                     ['flex: 1 0 100px', 'grow shrink basis'], ['order, align-self', 'per item']], color='black', size=25),
     CodeFile(L(12) + 14, 'html/portfolio/style.css', 11, 12, size=22, gap=34, label='portfolio style.css (lines 11-12): space-between -> logo left, links right'))

p = page('Flexbox Numerical: flex-grow & flex-shrink', 14)
FG = flex_grow(); FS = flex_shrink(); MF = dict(MEAS['flex'])
beat(p, f'''Now a numerical most videos skip. Row one: a six hundred pixel container with three items, each with a basis of one hundred, and grow values one, two and three. Free space: six hundred minus three hundred: three hundred pixels. It's shared one to two to three, so in sixths: fifty, one hundred and one fifty. Add each basis: one fifty, two hundred, and two fifty. Chrome measured exactly those.''',
     CodeFile(L(0) - 4, 'css/flex.html', 9, 16, size=22, gap=32, w=1300, label='flex.html (lines 9-16)'),
     T(6, f'Grow: free = 600 − 300 = [h:300 px] -> 300 × 1/6, 2/6, 3/6 = 50, 100, 150', size=29, color='black'),
     T(7, f'widths = 100 + 50, 100 + 100, 100 + 150 = [h:{FG[0]:g}, {FG[1]:g}, {FG[2]:g}]     Chrome: {MF["g1"]:g}, {MF["g2"]:g}, {MF["g3"]:g} ✓', size=29, color='black'),
     ImgW(1520, 250, 200, 'flex.png'))
beat(p, f'''Row two: items with basis three hundred, three hundred and two hundred: eight hundred in total, two hundred too wide. Shrinking is weighted by shrink times basis: three hundred, six hundred and two hundred, total eleven hundred. So item one loses two hundred times three over eleven: fifty-four point five five, leaving two forty-five point four five. Item two loses one oh nine point oh nine, leaving one ninety point nine one. Item three loses thirty-six point three six, leaving one sixty-three point six four. Chrome agrees to two decimals.''',
     T(9, 'Shrink: overflow = 800 − 600 = [h:200 px];  weights = shrink × basis = 300, 600, 200 (sum 1100)', size=29, color='black'),
     Tab(180, L(10) - 10, [200, 520, 300, 300], 48, [['Item', 'Loses 200 × weight / 1100', 'Width', 'Chrome'],
                                                    ['s1', '200 × 300/1100 = 54.55', f'{FS[0]:.2f}', f'{MF["s1"]:.2f}'], ['s2', '200 × 600/1100 = 109.09', f'{FS[1]:.2f}', f'{MF["s2"]:.2f}'],
                                                    ['s3', '200 × 200/1100 = 36.36', f'{FS[2]:.2f}', f'{MF["s3"]:.2f}']], color='blue', size=26,
         fills={(i, 3): 'green' for i in range(1, 4)}),
     Stamp(1600, L(10), 'NUMERICAL', rot=-6))

p = page('CSS Grid & the fr Unit Numerical', 14)
MG = dict(MEAS2['grid'])
beat(p, '''Flexbox is one-dimensional: a row or a column. Grid is two-dimensional: rows and columns together, perfect for page layouts. Grid-template-columns defines the columns, and grid-template-areas lets you draw the layout with names: header across the top, aside and main in the middle, footer at the bottom. Each child then takes its place with grid-area.''',
     CodeFile(L(0) - 4, 'css/grid.html', 9, 17, size=22, gap=32, w=1000, label='grid.html (lines 9-17)'),
     ImgW(1240, 250, 480, 'grid.png'),
     T(0, '[h:Flexbox] = 1-D: a row OR a column', x=1240, y=L(4), size=26, color='black'), T(0, '[h:Grid] = 2-D: rows AND columns', x=1240, y=L(5), size=26, color='black'))
beat(p, f'''The f r unit means a fraction of the free space. A one thousand pixel grid with columns two hundred, one f r and two f r, and a twenty pixel gap. Free space: one thousand minus two hundred minus two gaps of twenty: seven sixty. That's split into three fractions: one f r is two fifty-three point three three, two f r is five oh six point six seven. Chrome measured {MG["#c2"]:.2f} and {MG["#c3"]:.2f}. Our portfolio uses repeat three, one f r, for three equal project cards.''',
     CodeFile(L(7) + 10, 'css/grid.html', 19, 21, size=24, gap=36, label='grid.html (lines 19-21)'),
     T(11, 'free = 1000 − 200 − 2 × 20 (gaps) = [h:760 px]  ->  1fr = 760 / 3', size=29, color='black'),
     Tab(180, L(12) - 14, [180, 220, 220, 220], 48, [['Column', '200px', '1fr', '2fr'], ['Width', '200', '253.33', '506.67'], ['Chrome', f'{MG["#c1"]:g}', f'{MG["#c2"]:.2f}', f'{MG["#c3"]:.2f}']],
         color='blue', size=26, fills={(2, c): 'green' for c in (1, 2, 3)}),
     T(13, 'portfolio: grid-template-columns: [h:repeat(3, 1fr)]', x=1080, size=26, color='green'),
     Stamp(1600, L(9), 'NUMERICAL', rot=-6))

# ===================================================================================== CH 15: RESPONSIVE & CSS3
p = chapter(15, 'Chapter fifteen. Responsive design and C S S 3 effects.')

p = page('Responsive Design & Media Queries', 15)
beat(p, '''Responsive design means one website that adapts to every screen: phone, tablet and desktop. It has four ingredients. The viewport meta tag, so phones don't zoom out. Fluid layouts, using percent, f r and max-width instead of fixed pixels. Flexible images, with max-width one hundred percent. And media queries: C S S that applies only when a condition is true, like the screen being seven sixty-eight pixels wide or less.''',
     T(0, '1. [h:viewport] meta · 2. [h:fluid] widths (%, fr, max-width) · 3. img { [h:max-width: 100%]; } · 4. [h:media queries]', size=28, color='black', y=L(0) + 10),
     CodeFile(L(1) + 20, 'html/portfolio/style.css', 41, 45, size=25, gap=38, w=880, label='portfolio style.css (lines 41-45)'),
     T(0, 'screen ≤ 768px:', x=180, y=L(6) + 10, size=27, color='black'), T(0, 'cards: 3 columns -> 1 column', x=180, y=L(7) + 4, size=27, color='blue'),
     T(0, 'header: row -> column', x=180, y=L(8) - 2, size=27, color='blue'),
     ImgW(1110, 310, 380, 'portfolio_desktop.png'), ImgH(1540, 300, 380, 'portfolio_mobile.png', frame='phone'),
     T(0, 'desktop', x=1250, y=590, size=26, color='grey'), T(0, 'phone', x=1590, y=716, size=26, color='grey'))
beat(p, '''Two strategies. Desktop-first writes the big layout, then fixes small screens with max-width queries, like our portfolio. Mobile-first writes the phone layout first, then adds bigger layouts with min-width queries. Mobile-first is recommended, because most users browse on phones. Common breakpoints are five seventy-six, seven sixty-eight, nine ninety-two and twelve hundred pixels. And clamp sets a fluid font size with a minimum and maximum, as in our heading.''',
     Tab(180, L(10), [380, 560, 600], 48, [['Strategy', 'Query', 'Start with'], ['Desktop-first', '@media (max-width: 768px)', 'big screens, fix small ones'],
                                         ['Mobile-first', '@media (min-width: 768px)', 'phones, add bigger layouts (recommended)']], color='black', size=26),
     T(14, 'breakpoints ≈ 576 · 768 · 992 · 1200 px    h1 { font-size: [h:clamp(1.8rem, 5vw, 3rem)]; }', size=27, color='black'))

p = page('CSS3 Effects: Transitions, Transforms & Animations', 15)
beat(p, '''C S S 3 added effects that used to need images or JavaScript. Border-radius rounds corners. Box-shadow adds a shadow: x offset, y offset, blur and colour. Linear-gradient blends colours. Transform rotates, scales, moves or skews an element without changing the layout around it. Text-shadow adds a shadow to text. Every tile in this screenshot uses one of these.''',
     CodeFile(L(0) - 4, 'css/effects.html', 11, 21, size=22, gap=31, w=1060, label='effects.html (lines 11-21)'),
     ImgW(1290, 250, 430, 'effects.png'))
beat(p, '''Transitions and animations add motion. A transition animates a property change between two states, usually triggered by hover or a class change: here, the tile scales up over point three seconds. An animation uses keyframes, can have many steps, and can run on its own and loop forever, like the pulse. Animate transform and opacity when you can: the browser handles them smoothly.''',
     Tab(180, L(8) - 4, [330, 600, 610], 48, [['', 'transition', 'animation'], ['Trigger', 'a change (hover, class)', 'runs by itself (on load)'], ['Steps', 'start -> end', 'many, with @keyframes'],
                                             ['Repeat', 'no', 'yes: infinite'], ['Example', 'transition: transform .3s;', 'animation: pulse 1.2s infinite;']], color='blue', size=26),
     T(14, 'Smooth: animate [h:transform] and [h:opacity] · transform does not move other boxes', size=28, color='black'),
     Stamp(1550, L(13) - 10, 'COMPARE', rot=-6))

p = page('CSS Sprites & a Navigation Bar', 15)
beat(p, '''Two classic topics. A C S S sprite is one image that holds many small icons. Instead of six image files, six H T T P requests, the browser downloads one, and C S S shows a thirty-two by thirty-two window of it by moving background-position. Our sprite has three icons on top, grey, and the same three in white below for hover. Home is at zero zero, profile at minus thirty-two zero, contact at minus sixty-four zero; on hover, shift up thirty-two pixels.''',
     CodeFile(L(0) - 4, 'css/sprite_nav.html', 12, 21, size=22, gap=32, w=1060, label='sprite_nav.html (lines 12-21)'),
     Img(1330, 260, 288, 192, 'sprite_zoom.png'),
     T(0, 'home', x=1350, y=240, size=22, color='grey'), T(0, 'user', x=1452, y=240, size=22, color='grey'), T(0, 'mail', x=1545, y=240, size=22, color='grey'),
     T(0, '0 0', x=1350, y=480, size=22, color='blue'), T(0, '-32px 0', x=1430, y=480, size=22, color='blue'), T(0, '-64px 0', x=1530, y=480, size=22, color='blue'),
     T(0, 'row 2 (y = -32px): hover', x=1330, y=510, size=22, color='red'))
beat(p, '''And a navigation bar is just a list of links, styled. A u l inside nav, with list-style none, display flex for a horizontal row, links as display block or flex with padding so the whole area is clickable, and a hover colour. In the screenshot, the mouse is over Profile: the background turns teal and the sprite shifts to the white icon. One image, one request, two states.''',
     ImgW(180, L(11) - 10, 640, 'sprite_nav.png'),
     T(0, 'nav bar = <nav><ul><li><a> + list-style: none', x=900, y=L(11) + 10, size=27, color='black'),
     T(0, '+ display: flex + padding + :hover', x=900, y=L(12) + 4, size=27, color='black'),
     T(0, 'sprite: 1 image = 1 HTTP request for all icons', x=900, y=L(13), size=27, color='green'))

p = page('Bootstrap & the 12-Column Grid Numerical', 15)
BD, BM = MEAS2['bootstrap_desktop'], MEAS2['bootstrap_mobile']
beat(p, '''Bootstrap is the most popular C S S framework: ready-made, responsive styles. Add its C S S file, and use classes. Container centres the content with a maximum width. Row holds columns. And the grid has twelve columns: col dash md dash four means: on medium screens and above, take four of the twelve columns, one third. Below medium, col dash twelve takes the full width. The breakpoints: s m five seventy-six, m d seven sixty-eight, l g nine ninety-two, x l twelve hundred, x x l fourteen hundred.''',
     CodeFile(L(0) - 4, 'css/bootstrap.html', 14, 20, size=22, gap=32, w=900, label='bootstrap.html (lines 14-20)'),
     Tab(1130, 236, [160, 220, 210], 44, [['Class', 'Screen width', 'Container'], ['(xs)', '< 576 px', '100%'], ['sm', '≥ 576', '540'], ['md', '≥ 768', '720'], ['lg', '≥ 992', '960'],
                                         ['xl', '≥ 1200', '1140'], ['xxl', '≥ 1400', '1320']], color='blue', size=24),
     T(7, 'col-md-4 = [h:4/12 = 33.33%] of the row on md+ screens · col-12 = full width below md', size=28, color='black', y=L(7) - 4))
beat(p, f'''Let's verify with numbers. In a one thousand pixel window, that's l g, so the container is nine sixty. Its padding is twelve pixels per side, and the row's gutter adds back eight per side, so the row is nine fifty-two. Each col dash m d dash four is a third: three seventeen point three three. Chrome measured three seventeen for all three. In a four hundred pixel phone, the columns stack, each the full {BM[0]} pixels. Other frameworks: Tailwind C S S, with utility classes, and Foundation. And Sass is a preprocessor that adds variables and nesting to C S S.''',
     ImgW(180, L(8) + 20, 560, 'bootstrap_desktop.png'), ImgH(800, L(8) + 20, 250, 'bootstrap_mobile.png', frame='phone'),
     T(0, f'1000px window -> lg -> container {MEAS2["bootstrap_desktop_container"]:g}', x=1000, y=L(9), size=27, color='black'),
     T(0, 'row = 960 − 2×12 (padding) + 2×8 (gutter) = [h:952]', x=1000, y=L(10), size=27, color='black'),
     T(0, f'col-md-4 = 952 / 3 = [h:317.33]   Chrome: {BD[0]} ✓', x=1000, y=L(11), size=27, color='green'),
     T(0, f'400px phone: col-12 = {BM[0]} px each (stacked)', x=1000, y=L(12), size=27, color='green'),
     T(0, 'also: Tailwind CSS · Foundation · Sass (variables, nesting)', x=1000, y=L(13) + 10, size=26, color='blue'),
     Stamp(1600, 120, 'NUMERICAL', rot=-6))
