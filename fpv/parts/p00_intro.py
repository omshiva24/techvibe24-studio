# ===================================================================================== INTRO
p = page('HTML Mini Project: Front Page Maker', 0, kind='cover')
beat(p, '''Today we're building a real HTML mini project, one that you will actually use. It's called Front Page Maker. You fill a small form, and it makes a neat front page for your assignment, lab record, or project report. Then you print it, or save it as a PDF.''')
beat(p, '''We'll build it from scratch with just HTML, CSS and JavaScript. No frameworks. Then we'll put it on GitHub, and make it live on the internet for free, with Vercel. By the end, you'll have a real project for your resume, and a link you can share with your whole class. Let's start.''')

# ===================================================================================== STEP 1: THE PROJECT AND THE PLAN
chapter(1, 'Step one. The project, and the plan.')

p = page('The Problem Every Student Has', 1)
beat(p, '''Here's the problem. Every semester, for every subject, you make a front page. You open Word, fight with the borders, centre the text, line up your details, and then you do it all again for the next subject. It wastes hours, and every student in your class has the same problem.''',
     S(0, 'Every semester, for every subject:'),
     *Flow(180, L(1) + 10, ['open Word', 'fix borders', 'centre text', 'line up details', 'repeat!'], w=290, h=76, gap=50, color='red', size=30),
     Stamp(1500, 120, 'HOURS WASTED', rot=-6))
beat(p, '''Our app does it in one minute. You type your details once. The page updates while you type. And one button prints it, or saves it as a PDF. Your details are also remembered, so next time, you only change the subject and the topic.''',
     S(5, 'Front Page Maker:'),
     *Flow(180, L(6) + 10, ['type details once', 'live A4 preview', 'print / save PDF'], w=420, h=80, gap=90, color='green', size=32, fill='green'),
     T(9, 'Details are remembered, so next time you only change the subject and topic.', size=32, color='blue'))
beat(p, '''And it's a great mini project. It's useful, so people will really open your link. And in one small project, you learn forms, page layout, printing, saving data in the browser, GitHub, and deployment.''',
     T(11, 'You will learn:  forms · layout · A4 printing · saving data · GitHub · deployment', size=32, font='bold', color='red'))

p = page('The Finished App', 1)
beat(p, '''This is the finished app. On the left is the form. On the right is a real A4 page. Everything you type appears on the page instantly, and you can even add your college logo.''',
     ImgW(180, 250, 1080, 'app_logo.png'),
     T(1, 'form on the left', x=1340, size=32, color='blue'), T(2, 'A4 page on the right', x=1340, size=32, color='blue'),
     T(3, 'updates as you type', x=1340, size=32, color='green'), T(4, 'optional college logo', x=1340, size=32, color='green'))
beat(p, '''There are three page styles: classic, with a double border. Modern, with a colour band at the top. And minimal, clean and simple.''',
     ImgH(1330, L(6) - 10, 300, 'page_classic.png'), ImgH(1580, L(6) - 10, 300, 'page_modern.png'),
     T(12, 'classic         modern', x=1350, size=28, color='red'))

p = page('On Phones and on Paper', 1)
beat(p, '''It works on phones too. On a small screen, the form comes first, and the A4 page shrinks to fit the screen.''',
     ImgH(220, 250, 700, 'mobile_page.png', frame='phone'),
     T(1, 'On a phone:', x=700, size=34, font='bold', color='black'),
     T(2, 'one column, and the page', x=700, size=32, color='blue'), T(3, 'shrinks to fit the screen', x=700, size=32, color='blue'))
beat(p, '''And when you print, or choose save as PDF, you get exactly one clean A4 page. No form, no buttons, no grey hints. Just your front page.''',
     ImgH(1300, 250, 700, 'print_page.png'),
     T(6, 'Printed / saved as PDF:', x=700, size=34, font='bold', color='black'),
     T(7, 'exactly one A4 page,', x=700, size=32, color='blue'), T(8, 'no form, no buttons, no hints', x=700, size=32, color='blue'),
     Stamp(1480, 120, 'A4 = 210 × 297 mm', rot=-6, size=28))

p = page('Three Files and How They Work Together', 1)
beat(p, '''The whole project is just three files. index dot html is the structure: the form and the page. style dot css is the look: the layout, the A4 size, and the print rules. And script dot js is the behaviour: the live preview, saving, the logo, and printing.''',
     Box(180, L(0) - 30, 480, 170, None, 'red', fill='pink'), T(0, 'index.html', x=210, size=36, font='bold', color='red'),
     T(1, 'STRUCTURE', x=210, size=28, color='black'), T(2, 'the form + the A4 page', x=210, size=28, color='black'),
     Box(720, L(0) - 30, 480, 170, None, 'blue', fill='sky'), T(0, 'style.css', x=750, size=36, font='bold', color='blue'),
     T(1, 'LOOK', x=750, size=28, color='black'), T(2, 'layout · A4 size · print', x=750, size=28, color='black'),
     Box(1260, L(0) - 30, 480, 170, None, 'green', fill='green'), T(0, 'script.js', x=1290, size=36, font='bold', color='green'),
     T(1, 'BEHAVIOUR', x=1290, size=28, color='black'), T(2, 'preview · save · logo · print', x=1290, size=28, color='black'))
beat(p, '''Here's how they work together. You type in the form. Every key press fires an input event. JavaScript reads the whole form, and copies each value into the matching place on the page. And the trick that connects a form field to its place on the page is one simple attribute, called data bind.''',
     *Flow(180, L(5), ['you type', 'input event', 'render()', 'page updates'], w=330, h=80, gap=70, color='blue', size=32, fill='sky'),
     T(8, '<input name="college">   ⟶   <p data-bind="college">', size=34, font='mono', color='red'),
     T(9, 'same name = connected', x=560, size=30, color='green'))
beat(p, '''So, create a folder called front page maker, and put these files in it. All you need is a browser, and a code editor like VS Code. Let's start with the HTML.''',
     T(11, 'front-page-maker/', size=32, font='mono', color='black'),
     T(12, '├── index.html   ├── style.css   ├── script.js   ├── README.md   └── LICENSE', size=28, font='mono', color='blue'),
     Stamp(1480, 120, '3 FILES', rot=-6))
