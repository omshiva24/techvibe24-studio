# ===================================================================================== STEP 7: JAVASCRIPT, SAVE, LOGO, FIT, PRINT
chapter(7, 'Step seven. JavaScript: saving, the logo, fitting the page, and printing.')

TOP = L(0) - 4
p = page('Saving with localStorage', 7)
beat(p, '''To remember your details, we use local storage: a small storage box inside your browser. In save, object from entries turns the form data into a plain object. JSON dot stringify turns that object into text, and local storage set item stores the text under our key.''',
     *CF(TOP, 'script.js', 35, 52, size=24, gap=32, w=1440),
     HLx(180, TOP, 32, 1, 5, 1440))
beat(p, '''If there's a logo, we save it too. And the try and catch? If storage is full, or the browser blocks it, the app simply carries on without saving, instead of crashing.''',
     HLx(180, TOP, 32, 3, 1, 1440, 'pink'), HLx(180, TOP, 32, 4, 2, 1440, 'pink'))
beat(p, '''load does the reverse. get item gives back the text, and JSON dot parse turns it into an object again. Then, for each key, form dot elements with that key finds the matching field, and we set its value. This one line works for text inputs, drop-downs, and even radio groups.''',
     HLx(180, TOP, 32, 8, 10, 1440, 'green'),
     T(13, 'save: object → JSON.stringify → setItem        load: getItem → JSON.parse → fields', size=30, color='red'),
     T(14, 'Stays in YOUR browser only. Nothing is uploaded.', size=30, font='bold', color='green'),
     Stamp(1500, 120, 'localStorage', rot=-6, size=30))

p = page('Reading the Logo with FileReader', 7)
beat(p, '''For the logo, we listen for the change event on the file input. e dot target dot files, zero, is the chosen file. If you cancel the picker, there's no file, so we simply return.''',
     *CF(TOP, 'script.js', 54, 65, size=26, gap=40, w=1400),
     HLx(180, TOP, 40, 6, 2, 1400))
beat(p, '''A FileReader reads the image. read as data URL turns the whole picture into one long text string, starting with data colon image. That text works directly as an image source. When reading finishes, onload runs: we show the logo, and save it.''',
     HLx(180, TOP, 40, 8, 3, 1400, 'pink'),
     T(12, 'readAsDataURL → "data:image/png;base64,iVBORw0K…" → works as <img src>', size=30, font='mono', color='red'))
beat(p, '''Show logo just sets the image source, and removes hidden. Because the picture is text now, it can also be saved in local storage with everything else.''',
     HLx(180, TOP, 40, 1, 4, 1400, 'green'),
     ImgH(1600, 600, 300, 'page_classic.png'), Stamp(1500, 120, 'FileReader', rot=-6, size=30))

p = page('Fitting the Page and the Buttons', 7)
beat(p, '''Remember the phone problem? fit solves it. We remove any old scaling, then divide the space we have, the wrap's width, by the page's width. If the screen is wide enough, math dot min keeps the scale at one. Otherwise, it shrinks.''',
     *CF(TOP, 'script.js', 67, 84, size=24, gap=32, w=1440),
     HLx(180, TOP, 32, 1, 5, 1440))
beat(p, '''One catch: transform scale only changes how the page looks, not the space it takes. So we set the wrap's height ourselves, to the page height times the scale. Otherwise there'd be a huge empty gap below the page on phones.''',
     HLx(180, TOP, 32, 5, 1, 1440, 'pink'),
     T(13, 'transform: scale() does NOT change layout size → set the wrapper height ourselves', size=30, color='red'))
beat(p, '''And the buttons. Print just calls window dot print. The browser's print dialog opens, and you can choose a printer, or save as PDF. Clear asks for confirmation, resets the form, hides the logo, deletes the saved data, and renders the empty page again.''',
     HLx(180, TOP, 32, 9, 9, 1440, 'green'),
     T(14, 'window.print() → choose a printer, or "Save as PDF"', size=30, font='bold', color='green'),
     Stamp(1500, 120, 'APP DONE', rot=-6))

p = page('Test It Before You Publish', 7)
beat(p, '''The app is complete. Before publishing, test it like a user. Open index dot html in Chrome. Fill every field. Switch all three styles. Add a logo. Reload the page, and check your details come back.''',
     *[x for i, s in enumerate(['Fill every field: does the page update as you type?', 'Switch Classic, Modern, Minimal', 'Add a logo image', 'Reload: do your details come back?'])
       for x in (Box(200, L(1 + i) - 34, 40, 40, None, 'green'), T(1 + i, s, x=270, size=32, color='black'))])
beat(p, '''Then press control P, and check the print preview: exactly one page, and no grey hints. And finally, press F12, turn on the phone view in developer tools, and check the page shrinks to fit. If all of this works, you're ready to publish.''',
     *[x for i, s in enumerate(['Ctrl + P: exactly ONE page, no grey hints?', 'F12 → phone view: does the page shrink to fit?', 'F12 → Console: no red errors?'])
       for x in (Box(200, L(5 + i) - 34, 40, 40, None, 'green'), T(5 + i, s, x=270, size=32, color='black'))],
     ImgH(1290, 250, 700, 'mobile_page.png', frame='phone'),
     Stamp(1500, 120, 'TEST IT', rot=-6))
