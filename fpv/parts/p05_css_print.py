# ===================================================================================== STEP 5: CSS, STYLES, PHONES, PRINTING
chapter(5, 'Step five. CSS: three page styles, phones, and printing.')

TOP = L(0) - 4
p = page('Three Page Styles', 5)
beat(p, '''The classic style uses a pseudo element: double colon before. It's an extra box that CSS creates for us. content empty string is required, or it won't appear. position absolute with inset ten millimetres places it ten millimetres inside every edge of the page. That's why the page had position relative.''',
     *CF(TOP, 'style.css', 118, 128, size=22, gap=32, w=1100),
     HLx(180, TOP, 32, 1, 7, 1100),
     T(1, '::before = an extra box', x=1340, size=30, color='blue'), T(2, 'inset: 10mm = 10 mm in', x=1340, size=30, color='blue'),
     T(3, 'from every edge', x=1340, size=30, color='blue'))
beat(p, '''Then a four pixel double border, and pointer events none, so this box never blocks a click. The modern style is a thick, fourteen millimetre top border in our accent colour, and blue headings. Minimal adds nothing at all.''',
     HLx(180, TOP, 32, 8, 3, 1100, 'pink'),
     ImgH(180, L(8) - 30, 330, 'page_classic.png'), ImgH(470, L(8) - 30, 330, 'page_modern.png'), ImgH(760, L(8) - 30, 330, 'page_minimal.png'))
beat(p, '''Notice: one class on the page decides the whole style. So switching styles is just changing that class, which JavaScript will do when you pick a radio button.''',
     T(9, 'class="page classic"', x=1120, size=32, font='mono', color='red'),
     T(10, 'class="page modern"', x=1120, size=32, font='mono', color='red'),
     T(11, 'one class = whole style', x=1120, size=32, color='green'),
     Stamp(1500, 120, '::before', rot=-6))

p = page('Phones: One Media Query', 5)
beat(p, '''For phones, one media query is enough. When the screen is nine hundred pixels wide or less, the app becomes one column: form first, then the page.''',
     *CF(TOP, 'style.css', 130, 133, size=24, gap=36, w=860),
     ImgH(1150, 240, 700, 'mobile_form.png', frame='phone'), ImgH(1530, 240, 700, 'mobile_page.png', frame='phone'))
beat(p, '''But the A4 page is still two ten millimetres wide, wider than any phone. CSS alone can't shrink it nicely, so in step seven, JavaScript will measure the screen and scale the page down to fit. You can see the result on the right.''',
     T(6, '@media (max-width: 900px) → one column', size=32, color='black'),
     T(8, 'The page is still 210 mm wide:', size=32, color='red'),
     T(9, 'JavaScript scales it to fit (step 7)', size=32, color='red'))

p = page('Printing: @page and @media print', 5)
beat(p, '''Now printing. at page tells the printer the paper size, A4, with zero margin. Zero, because our page already has its own padding and border.''',
     *CF(TOP, 'style.css', 135, 145, size=22, gap=32, w=1180),
     HLx(180, TOP, 32, 1, 1, 1180),
     ImgH(1440, 250, 600, 'print_page.png'))
beat(p, '''at media print holds rules that apply only when printing. Everything with the class no print disappears: the header, the form, and the footer. The grid becomes a normal block, and we remove the shadow and any phone scaling. Only the page is left.''',
     HLx(180, TOP, 32, 3, 5, 1180, 'pink'))
beat(p, '''Two clever lines. visibility hidden on empty fields: grey hints never print, but they keep their space, so the layout doesn't jump. And print colour adjust exact: browsers skip background colours when printing to save ink. This forces the blue band of the modern style to print.''',
     HLx(180, TOP, 32, 8, 2, 1180, 'green'),
     T(12, 'visibility: hidden = invisible but keeps its space', size=31, color='red'),
     T(13, 'print-color-adjust: exact = print the background colour too', size=31, color='red'),
     Stamp(1500, 120, 'PRINT', rot=-6))
