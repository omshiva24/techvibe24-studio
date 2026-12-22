# ===================================================================================== STEP 3: HTML, THE A4 PAGE
chapter(3, 'Step three. The HTML for the A4 page.')

TOP = L(0) - 4
p = page('The Page and data-bind', 3)
beat(p, '''Now the right side. A section with the id wrap holds the page. Inside it, an article with the id page. It has two classes: page, and classic, the default style. The image for the logo starts hidden, so an empty box never shows.''',
     *CF(TOP, 'index.html', 79, 94, size=22, gap=32, w=1320),
     HLx(180, TOP, 32, 1, 3, 1320))
beat(p, '''And here's the trick that connects everything: data bind. Any attribute that starts with data dash is yours to invent. We give each place on the page a data bind with the same name as its form field. So data bind equals college, matches the input with name equals college.''',
     HLx(180, TOP, 32, 4, 2, 1320, 'pink'),
     T(12, '<input name="college">  ⟷  <p data-bind="college">', size=32, font='mono', color='red'),
     T(13, 'same word = JavaScript will copy the value here', size=32, color='green'))
beat(p, '''The text inside each element, like YOUR COLLEGE NAME, is a hint. It shows in grey while the field is empty. And when two values sit on one line, like the document type and its number, we wrap each one in a span.''',
     HLx(180, TOP, 32, 7, 3, 1320, 'green'),
     T(14, 'text inside = grey hint while empty   ·   <span> = two values on one line', size=32, color='blue'),
     Stamp(1500, 120, 'data-bind', rot=-6))

p = page('The Details Table and Signatures', 3)
beat(p, '''For the student details, we use a table. Each row has a th, the label, like Name, and a td, the value. And every td has its data bind. Tables are perfect for label and value pairs like this.''',
     *CF(TOP, 'index.html', 96, 115, size=22, gap=30, w=1180),
     HLx(180, TOP, 30, 1, 5, 1180),
     ImgH(1440, 250, 560, 'page_empty.png'))
beat(p, '''Then the submit section, with two paragraphs: who you submit to, and the date. And the signature area: just two spans. CSS will draw a line above each one, so you can sign there after printing.''',
     HLx(180, TOP, 30, 8, 6, 1180, 'pink'), HLx(180, TOP, 30, 15, 4, 1180, 'green'),
     T(14, 'empty page = all grey hints (right)', x=1380, size=28, color='grey'))

p = page('The Footer and the Script Tag', 3)
beat(p, '''At the bottom, a footer. details and summary give us a section you can open and close, with no JavaScript at all. The open attribute shows it open at first. Inside, a strong why I made this message, and your credit line with the copyright.''',
     *CF(TOP, 'index.html', 120, 133, size=22, gap=32, w=1540),
     HLc(TOP, 32, 1, 2, w=1540),
     ImgW(200, L(9), 900, 'footer.png'))
beat(p, '''And the very last line in the body loads script dot js. Why at the end? Because by then, all the HTML above it already exists. If we loaded it in the head, the script would run before the form exists, and get element by id would find nothing.''',
     HLc(TOP, 32, 12, 1, w=1540, color='pink'),
     T(11, '<script> at the END of <body>:', x=1160, size=28, color='red'),
     T(12, 'the HTML exists before the JS runs', x=1160, size=28, color='red'),
     T(13, '(or use <script defer> in the head)', x=1160, size=28, color='grey'))
beat(p, '''That's all the HTML. If you open it in the browser now, it works, but it looks plain. Let's fix that with CSS.''',
     Stamp(1500, 120, 'HTML DONE', rot=-6))
