# ===================================================================================== STEP 6: JAVASCRIPT, LIVE PREVIEW
chapter(6, 'Step six. JavaScript: the live preview.')

TOP = L(0) - 4
p = page('Grabbing Elements and Remembering Hints', 6)
beat(p, '''Open script dot js. First, we grab the elements we need by their ids: the form, the page, the wrap around it, and the logo image. And a constant, SAVE KEY, the name we'll save our data under.''',
     *CF(TOP, 'script.js', 4, 20, size=24, gap=34, w=1300),
     HLx(180, TOP, 34, 0, 5, 1300))
beat(p, '''Next, query selector all, with data bind in square brackets, finds every element that has a data bind attribute. For each one, we save its starting text, the hint, into dataset dot hint. dataset is how JavaScript reads and writes data dash attributes.''',
     HLx(180, TOP, 34, 6, 4, 1300, 'pink'),
     T(12, 'querySelectorAll("[data-bind]") = every element with that attribute', size=30, color='red'),
     T(13, 'el.dataset.hint  ⟷  the attribute data-hint', size=30, color='red'))
beat(p, '''And a small helper, format date. The date input gives year, month, day. We split it at the dashes, unpack the three parts, and join them back in the order day, month, year, using a template string with backticks.''',
     HLx(180, TOP, 34, 11, 6, 1300, 'green'),
     T(14, "'2026-12-22'.split('-')  →  ['2026', '12', '22']  →  `22-12-2026`", size=30, font='mono', color='green'),
     Stamp(1500, 120, 'SETUP', rot=-6))

p = page('The render Function', 6)
beat(p, '''Now the heart of the app: render. new FormData of form reads every field that has a name, in one line. Then data dot get with a name gives that field's value. This is why the name attributes mattered so much.''',
     *CF(TOP, 'script.js', 22, 33, size=26, gap=40, w=1300),
     HLx(180, TOP, 40, 1, 2, 1300),
     Box(1520, 250, 330, 250, None, 'blue', fill='sky'), T(0, 'FormData', x=1545, y=290, size=30, font='bold', color='blue'),
     T(0, 'college → "Your…"', x=1545, y=335, size=24, font='mono', color='black'), T(0, 'topic → "CPU…"', x=1545, y=375, size=24, font='mono', color='black'),
     T(0, 'theme → "classic"', x=1545, y=415, size=24, font='mono', color='black'), T(0, '… every named field', x=1545, y=460, size=24, color='grey'))
beat(p, '''Then, for each data bind element, we read its key, get the value with the same name, and trim extra spaces. If the key is date, we format it. Then text content becomes the value, or, if it's empty, the hint.''',
     HLx(180, TOP, 40, 3, 5, 1300, 'pink'))
beat(p, '''class list toggle adds the class empty when there is no value, and removes it when there is one. That's the grey hint from the CSS. And the last line sets the page's class to page, plus the chosen theme. That's all it takes to switch styles.''',
     HLx(180, TOP, 40, 8, 1, 1300, 'green'), HLx(180, TOP, 40, 10, 1, 1300, 'green'),
     T(12, 'classList.toggle("empty", !value)  →  grey only while empty', size=30, color='red'),
     T(13, 'page.className = "page " + theme  →  switch the whole style', size=30, color='red'),
     Stamp(1500, 120, 'THE HEART', rot=-6))

p = page('Making It Live: the input Event', 6)
beat(p, '''But who calls render? This line. form dot add event listener input. The input event fires on every key press, every drop-down change, and every radio click inside the form.''',
     *CF(TOP, 'script.js', 86, 92, size=28, gap=44, w=1300),
     HLx(180, TOP, 44, 1, 1, 1300))
beat(p, '''And here's a smart detail. We don't add fifteen listeners, one for each field. Events bubble up: an input event in any field travels up to the form. So one listener on the form handles all of them. Each time, we render, and we save.''',
     *Flow(180, L(7) + 10, ['type in any field', 'event bubbles up', 'form listener', 'render() + save()'], w=330, h=80, gap=70, color='blue', size=30, fill='sky'),
     T(10, 'one listener on the form instead of 15 on the fields', size=32, color='red'))
beat(p, '''When the window is resized, we fit the page again. And at the very end, when the page first opens, we run load, render and fit once, so saved details show up straight away. Now let's write those three.''',
     HLx(180, TOP, 44, 2, 5, 1300, 'green'),
     T(12, 'start-up: load() → render() → fit()', size=32, font='bold', color='green'),
     Stamp(1500, 120, 'BUBBLING', rot=-6))
