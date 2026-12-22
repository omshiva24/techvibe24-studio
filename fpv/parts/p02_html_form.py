# ===================================================================================== STEP 2: HTML, THE FORM
chapter(2, 'Step two. The HTML form.')

TOP = L(0) - 4
p = page('The Skeleton of index.html', 2)
beat(p, '''Open index dot html. Every HTML page starts the same way. The doctype says this is modern HTML. lang equals en tells screen readers and search engines the language. Inside the head, charset U T F 8 makes every character show correctly.''',
     *CF(TOP, 'index.html', 1, 19, size=22, gap=30, wrap=100))
beat(p, '''Now the most important line for phones: the viewport meta tag. Without it, a phone shows a tiny, zoomed-out desktop page. Then the title for the browser tab, a description for Google, the author, which is you, and the link to our stylesheet.''',
     HLc(TOP, 30, 4, 1, w=1540), HLc(TOP, 30, 9, 1, w=1540, color='pink'),
     T(13, 'viewport = phone-friendly   ·   <link> = connect style.css', size=32, color='red'))
beat(p, '''In the body, a header with the app name. Notice its class: no print. We'll use that class to hide things when printing. Then main, with the class app, which will hold our two columns. And the form, with the id form. JavaScript will find it by that id.''',
     HLc(TOP, 30, 12, 1, w=1540, color='green'), HLc(TOP, 30, 19, 1, w=1540, color='green'),
     T(14, 'class="no-print" = hide when printing   ·   id="form" = JavaScript finds it', size=32, color='green'),
     Stamp(1500, 120, 'SKELETON', rot=-6))

p = page('fieldset, legend and label', 2)
beat(p, '''Inside the form, we group related fields with a fieldset. The legend is the title of the group, here, Document. It draws a neat box with the title on its border, for free.''',
     *CF(TOP, 'index.html', 20, 35, size=22, gap=32, w=1180),
     HLx(180, TOP, 32, 0, 2, 1180),
     ImgW(1430, 260, 420, 'form_document.png'))
beat(p, '''Each field is wrapped in a label. That way, clicking the text focuses the input, which also helps screen readers. The name attribute is the most important part. name equals topic is the key that JavaScript will use to find this value. And placeholder shows grey example text.''',
     HLx(180, TOP, 32, 11, 2, 1180, 'pink'),
     T(12, 'name="topic"  →  the KEY JavaScript uses', size=32, font='bold', color='red'),
     T(13, 'placeholder  →  grey example text', size=32, color='blue'))
beat(p, '''A select gives a drop-down with our four document types. And class wide will make a field take the full row. We'll write that rule in CSS.''',
     HLx(180, TOP, 32, 3, 6, 1180, 'green'),
     T(14, '<select> = drop-down   ·   class="wide" = full row (CSS later)', size=32, color='green'))

p = page('File and Date Inputs', 2)
beat(p, '''The next fieldsets are the same pattern: student details, college details, and who you submit to. Two inputs here are special. The first is type equals file, for the college logo. accept equals image slash star means the file picker shows only images.''',
     *CF(TOP, 'index.html', 46, 61, size=22, gap=32, w=1320),
     HLx(180, TOP, 32, 7, 1, 1320))
beat(p, '''Notice it has an id, but no name. That's on purpose. We'll read the image ourselves in JavaScript, and we don't want it mixed with the text fields.''',
     T(11, 'type="file" has an id but NO name: JavaScript reads it separately', size=32, color='red'))
beat(p, '''The second is type equals date. On phones and laptops it shows a calendar picker. Its value is always year, month, day, like 2026 dash 12 dash 22. We'll turn it into the Indian format, day, month, year, in JavaScript.''',
     HLx(180, TOP, 32, 14, 1, 1320, 'green'),
     T(12, 'type="date" → calendar picker; value is always 2026-12-22 (YYYY-MM-DD)', size=32, color='green'),
     Stamp(1500, 120, 'SPECIAL', rot=-6))

p = page('Radio Buttons and Buttons', 2)
beat(p, '''For the page style, we use radio buttons. All three share the same name, theme, so you can pick only one. Each has its own value: classic, modern or minimal. And checked makes classic the default.''',
     *CF(TOP, 'index.html', 63, 77, size=22, gap=32, w=1540),
     HLc(TOP, 32, 3, 3, w=1540))
beat(p, '''Now a trap that catches many beginners. Inside a form, a button's default type is submit. Clicking it would reload the page, and everything you typed would vanish. So we write type equals button on both buttons.''',
     HLc(TOP, 32, 10, 2, w=1540, color='pink'),
     T(11, '[r:Trap:] a <button> inside a form submits it by default → page reloads!', size=32, color='black'),
     T(12, 'Fix: type="button"', size=32, font='bold', color='green'))
beat(p, '''And below the buttons, a small note that tells users their details stay in their own browser. That builds trust, and it's true, as you'll see in the JavaScript part.''',
     HLc(TOP, 32, 13, 1, w=1540, color='green'),
     Stamp(1500, 120, 'TRAP!', rot=-6))
