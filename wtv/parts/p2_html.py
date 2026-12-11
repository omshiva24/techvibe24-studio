# ===================================================================================== CH 7: HTML BASICS
p = chapter(7, 'Unit two: H T M L. Chapter seven. H T M L basics.')

p = page('What Is HTML? Tags, Elements & Attributes', 7)
TAG = '<a href="about.html">About us</a>'
cx = lambda i: 300 + i * 27.6
beat(p, '''H T M L stands for HyperText Markup Language. It's not a programming language: it has no loops or logic. It's a markup language: you mark up content with tags, to tell the browser what each part is: a heading, a paragraph, a link. Look at this link. The start tag, a, opens it. Inside the start tag is an attribute: a name, href, equals a value in quotes. Then the content, the text the user sees. And the end tag, with a slash, closes it.''',
     M(300, L(2), TAG, size=46),
     Ln([(cx(0), L(2) + 18), (cx(21) - 4, L(2) + 18)], 'red', 4), Ln([(cx(21) + 2, L(2) + 18), (cx(29) - 4, L(2) + 18)], 'green', 4), Ln([(cx(29) + 2, L(2) + 18), (cx(33), L(2) + 18)], 'red', 4),
     T(3, 'start tag', x=cx(7), y=L(3) + 14, size=30, color='red'), T(3, 'content', x=cx(22), y=L(3) + 14, size=30, color='green'), T(3, 'end tag', x=cx(29), y=L(3) + 14, size=30, color='red'),
     T(0, 'attribute name', x=cx(1), y=L(1) - 16, size=28, color='blue'), T(0, 'attribute value', x=cx(10), y=L(1) - 16, size=28, color='blue'),
     Arr(cx(5), L(1) - 8, cx(5), L(2) - 36, 'blue', head=True), Arr(cx(14), L(1) - 8, cx(14), L(2) - 36, 'blue'),
     T(0, '[h:element] = start tag + content + end tag', x=1340, y=L(2) - 20, size=30, color='black'),
     T(0, '[h:void] elements have no end tag:', x=1340, y=L(3) - 10, size=30, color='black'), T(0, '<br> <img> <input> <meta> <hr> <link>', x=1340, y=L(4) - 16, size=28, color='blue'),
     T(5, 'Global attributes (any tag): [h:id] (unique) · [h:class] (group) · [h:style] · [h:title] (tooltip) · [h:lang] · [h:hidden]', size=29, color='black'))
beat(p, '''Every H T M L page has the same skeleton. Here's the start of our portfolio project. The doctype tells the browser to use standards mode, H T M L 5. The html element wraps everything, with lang equals en for the language. The head holds information about the page that isn't shown: the character set, U T F 8; the viewport for phones; a description for search engines; the title on the browser tab; and a link to the C S S file. The body holds everything you see.''',
     CodeFile(L(7) - 10, 'html/portfolio/index.html', 1, 10, size=22, gap=32, w=1150),
     *[T(0, t, x=1350, y=L(7) - 10 + 32 * (i + 1) + 4, size=24, color=c) for i, t, c in [(0, '<- standards mode (HTML5)', 'red'), (2, '<- info about the page', 'black'),
        (3, '<- character encoding', 'grey'), (4, '<- phones: device width', 'grey'), (5, '<- search-result snippet', 'grey'), (6, '<- browser tab text', 'grey'),
        (7, '<- external CSS file', 'grey'), (9, '<- everything you see', 'black')]])

p = page('Text Tags, Block vs Inline & Entities', 7)
beat(p, '''The text tags. h1 to h6 are headings, h1 the most important: use one h1 per page. p is a paragraph, br a line break, and hr a thematic break, drawn as a line. Now an exam favourite: strong versus b. Both look bold, but strong means this is important, and screen readers can stress it. b is just bold, with no meaning. Same with em, emphasis, versus i, italic. Prefer the meaningful, or semantic, tags.''',
     Tab(180, 236, [230, 520, 230, 560], 50, [['Tag', 'Meaning', 'Tag', 'Meaning'], ['<h1>..<h6>', 'headings (one h1 per page)', '<strong>', 'important (bold): semantic'],
                                           ['<p>', 'paragraph', '<b>', 'bold only: no meaning'], ['<br>', 'line break', '<em> / <i>', 'emphasis / italic only'],
                                           ['<hr>', 'thematic break (line)', '<sub> <sup>', 'H₂O, x²'], ['<pre>', 'keeps spaces + line breaks', '<mark>', 'highlighted text'],
                                           ['<blockquote>', 'long quotation', '<code>', 'computer code']], color='blue', size=26))
beat(p, '''Elements are either block or inline. A block element starts on a new line and takes the full width: div, p, headings, lists, tables and forms. An inline element sits inside a line and takes only the width it needs: span, a, img, strong and em. Some characters are special in H T M L, so we write entities: ampersand l t semicolon for less-than, g t for greater-than, a m p for the ampersand itself, n b s p for a space that doesn't break, and copy for the copyright sign. And comments go between these arrows: the browser ignores them.''',
     Tab(180, L(8) - 4, [250, 620], 50, [['', 'Examples'], ['Block', '<div> <p> <h1> <ul> <table> <form>'], ['Inline', '<span> <a> <img> <strong> <em>']], color='black', size=26),
     T(0, 'Block: new line, full width.  Inline: inside a line, only as wide as needed', x=180, y=L(11) + 20, size=27, color='green'),
     Tab(1110, L(8) - 4, [250, 360], 50, [['Write', 'Shows'], ['&lt;  &gt;', '<  >'], ['&amp;', '&'], ['&nbsp;', '(space that never breaks)'], ['&copy;', '©']], color='blue', size=26),
     M(180, L(13), '<!-- a comment: the browser ignores this -->', size=28, color='grey'))

p = page('HTML Versions, XHTML & Meta Tags', 7)
beat(p, '''H T M L has had many versions. H T M L 2.0 in 1995, 3.2 in 1997 and 4.01 in 1999. Then X H T M L 1.0 in 2000, which is H T M L rewritten with the strict rules of X M L. H T M L 5 became a W 3 C recommendation in 2014, and since 2019 there's just one H T M L: the living standard, maintained by the WHATWG, the browser makers' group, and updated continuously. When someone says H T M L 5 today, they mean modern H T M L.''',
     Tab(180, 236, [300, 160, 1080], 48, [['Version', 'Year', 'Notes'], ['HTML 2.0', '1995', 'first standard (IETF RFC 1866)'], ['HTML 3.2 / 4.01', '1997 / 1999', 'W3C; tables, CSS support, frames'],
                                         ['XHTML 1.0', '2000', 'HTML written with strict XML rules'], ['HTML5', '2014', 'semantic tags, audio, video, canvas, new inputs, APIs'],
                                         ['Living Standard', '2019-', 'one HTML, by WHATWG, always updated']], color='blue', size=26))
beat(p, '''Here's the classic comparison: H T M L versus X H T M L. In X H T M L, tags must be lowercase, every tag must be closed, so b r becomes b r slash, attribute values must be in quotes, attributes can't be minimised, so checked becomes checked equals checked, and a single error stops the page, because it's parsed as X M L. H T M L is forgiving. Meta tags in the head describe the page: charset, viewport, description, author, and refresh, which reloads or redirects a page.''',
     Tab(180, L(7) - 6, [330, 580, 630], 48, [['', 'HTML', 'XHTML'], ['Tag case', 'any case', 'lowercase only'], ['Closing tags', 'some optional; <br>', 'all closed; <br />'],
                                             ['Attributes', 'quotes optional; checked', 'quotes needed; checked="checked"'], ['Errors', 'forgiving', 'one error stops the page (XML parser)']],
         color='black', size=26),
     M(180, L(13) - 4, '<meta charset="UTF-8">  <meta name="author" content="Riya">  <meta http-equiv="refresh" content="5">', size=22, color='blue'),
     Stamp(1480, 110, 'MOST ASKED', rot=-6))

# ===================================================================================== CH 8: LISTS, LINKS, IMAGES, TABLES
p = chapter(8, 'Chapter eight. Lists, links, images and tables.')

p = page('Lists: Ordered, Unordered & Description', 8)
beat(p, '''H T M L has three kinds of lists. An ordered list, o l, numbers its items: use it when order matters, like steps. An unordered list, u l, uses bullets. Each item is an l i, list item. Lists can be nested: here, a u l inside the third item. The third kind is the description list, d l, with terms, d t, and descriptions, d d: perfect for a glossary. On the right is this exact page in Chrome.''',
     CodeFile(L(0) - 4, 'html/basics/lists_links.html', 16, 31, size=24, gap=33, w=900, label='lists_links.html (lines 16-31)'),
     ImgW(1160, 250, 560, 'lists_links.png'))
beat(p, '''Ordered lists have useful attributes. Type changes the numbering: one, capital A, small a, capital I, or small i for Roman numerals. Start begins at another number, and reversed counts down. For bullets, use C S S, list-style-type: disc, circle or square.''',
     T(0, '<ol type="A">  A, B, C', x=1160, y=L(12) - 6, size=26, color='blue', font='mono'), T(0, '<ol type="i">  i, ii, iii', x=1160, y=L(12) + 34, size=26, color='blue', font='mono'),
     T(0, '<ol start="5" reversed>', x=1160, y=L(13) + 20, size=26, color='blue', font='mono'), T(0, 'bullets: CSS list-style-type', x=1160, y=L(14) + 6, size=26, color='green'))

p = page('Links & Images', 8)
beat(p, '''Links use the anchor tag, a, with href. A relative link points to a file on the same site, like table dot h t m l. An absolute link has the full U R L. Target equals underscore blank opens a new tab, and add rel equals noopener for security, so the new page can't control yours. Mailto opens the email app, and a hash with an i d jumps to that element on the same page.''',
     CodeFile(L(0) - 4, 'html/basics/lists_links.html', 34, 45, size=23, gap=33, w=1190, label='lists_links.html (lines 34-45)'),
     Tab(180, L(8) + 8, [420, 560], 46, [['Link', 'Example'], ['relative', 'href="table.html"'], ['absolute', 'href="https://..."'], ['new tab (safe)', 'target="_blank" rel="noopener"'],
                                        ['email / phone', 'href="mailto:..."  "tel:..."'], ['same page', 'href="#join" -> id="join"']], color='blue', size=25))
beat(p, '''Images use the void tag img. Src is the file, and alt is the text alternative: screen readers read it, and it shows if the image fails, so it's required for accessibility. Width and height reserve space, so the page doesn't jump while loading. Figure and figcaption add a caption. Formats: J P E G for photos, P N G for sharp graphics and transparency, G I F for simple animation, S V G for logos and icons that scale perfectly, and WebP and AVIF, modern formats with smaller files.''',
     Tab(1230, L(8) + 8, [180, 310], 46, [['Format', 'Best for'], ['JPEG', 'photos'], ['PNG', 'sharp, transparent'], ['GIF', 'simple animation'], ['SVG', 'logos, icons (vector)'],
                                          ['WebP, AVIF', 'smaller modern files']], color='black', size=25),
     T(0, '[h:alt] is required: screen readers + broken images', x=180, y=L(14) - 4, size=28, color='black'),
     Stamp(1500, 110, 'ACCESSIBILITY', rot=-6))

p = page('Tables: rowspan & colspan Numerical', 8)
beat(p, '''Tables show data in rows and columns. Table holds everything; caption gives it a title; t r is a table row; t h is a header cell, bold and centred; and t d is a data cell. For big tables, group rows with thead, tbody and tfoot. Two important attributes: colspan makes a cell stretch across several columns, and rowspan makes it stretch down several rows. Here's a real timetable.''',
     CodeFile(L(0) - 4, 'html/basics/table.html', 14, 20, size=24, gap=36, label='table.html (lines 14-20)'),
     T(6, '[h:<tr>] row · [h:<th>] header cell · [h:<td>] data cell · [h:<caption>] title · [h:<thead> <tbody> <tfoot>] groups', size=28, color='black'))
G = [['Day', '9-10', '10-11', '11-12'], ['Mon', 'WT', 'WT Lab', '(WT Lab)'], ['(Mon)', 'DBMS', 'CN', 'OS'], ['Tue', 'Seminar', '(Seminar)', '(Seminar)']]
beat(p, '''Now the numerical: how many cells do you write? The grid is four rows by four columns: sixteen slots. Row one: four header cells. Row two: Mon with rowspan two, W T, and W T Lab with colspan two: three cells fill four slots. Row three: Mon from above already takes the first slot, so only three cells: D B M S, C N and O S. Row four: Tue and Seminar with colspan three: two cells. Total: four plus three plus three plus two, twelve cells for sixteen slots. The rule: in every row, the cells' colspans plus the slots taken by rowspans from above must equal the number of columns.''',
     ImgW(180, L(7) + 10, 540, 'table.png'),
     Tab(800, L(7) - 6, [110, 130, 150, 150, 150, 200], 48, [['', 'col 1', 'col 2', 'col 3', 'col 4', 'cells written'], ['row 1', 'Day', '9-10', '10-11', '11-12', '4'],
                                                          ['row 2', 'Mon ↓', 'WT', 'WT Lab ->', '->', '3'], ['row 3', '(Mon)', 'DBMS', 'CN', 'OS', '3'],
                                                          ['row 4', 'Tue', 'Seminar ->', '->', '->', '2']], color='blue', size=25,
         fills={(2, 1): 'yellow', (3, 1): 'yellow', (2, 3): 'green', (2, 4): 'green', (4, 2): 'green', (4, 3): 'green', (4, 4): 'green'}),
     T(13, '4 + 3 + 3 + 2 = [h:12 cells] for 4 × 4 = 16 slots', x=800, size=30, color='black'),
     T(14, 'rule: colspans + rowspan slots from above = columns', x=800, size=27, color='green'),
     Stamp(1600, L(0) - 10, 'NUMERICAL', rot=-6))

p = page('Frames & iframes', 8)
beat(p, '''Frames are in many syllabi, so let's be clear. In H T M L 4, a frameset split the browser window into separate frames, each loading a different page: for example, a menu on the left and content on the right. Frameset, frame and noframes were removed in H T M L 5, because they broke bookmarks and the back button, confused search engines and screen readers, and were hard to print. Today we use C S S layouts instead.''',
     Card(L(0), ['<!-- HTML 4.01 only: obsolete in HTML5 -->', '<frameset cols="25%, 75%">', '  <frame src="menu.html" name="menu">', '  <frame src="home.html" name="content">',
                 '  <noframes>Your browser does not support frames.</noframes>', '</frameset>'], 'old: frameset (removed)', size=25, gap=38, w=1000, fill='pink', color='red', lab_color='red'),
     Box(1290, L(0), 140, 250, 'menu', 'blue', size=28, fill='sky'), Box(1430, L(0), 290, 250, 'content', 'green', size=28, fill='green'),
     T(0, 'cols="25%, 75%"', x=1400, y=L(5) + 16, size=26, color='grey'),
     T(6, 'Removed because: bookmarks + back button broke · bad for SEO + screen readers · printing problems', size=27, color='red'))
beat(p, '''What's still used is the inline frame, iframe: one page embedded inside another, like a YouTube video or a Google map. Use the sandbox attribute to restrict what the embedded page can do. And on your own site, protect against clickjacking, where an attacker hides your page in an invisible frame, by sending the header Content-Security-Policy frame-ancestors, or the older X-Frame-Options.''',
     Code(L(8), ['<iframe src="https://www.youtube.com/embed/VIDEO_ID" width="560" height="315"', '        title="Intro video" sandbox="allow-scripts allow-same-origin"></iframe>'],
          'today: iframe (still used)', size=25, gap=40),
     T(11, 'Uses: YouTube videos, maps, payment widgets · [h:sandbox] restricts the embedded page', size=28, color='black'),
     T(12, 'Stop [r:clickjacking]: send  Content-Security-Policy: frame-ancestors \'self\'  (or X-Frame-Options)', size=28, color='black'))

# ===================================================================================== CH 9: FORMS
p = chapter(9, 'Chapter nine. H T M L forms.')

p = page('The Form Element: GET vs POST', 9)
beat(p, '''Forms collect user input and send it to the server. The form element has two key attributes. Action is the U R L that receives the data. Method is G E T or POST. Every input needs a name: the browser sends name equals value pairs. And enctype says how the data is encoded: the default, U R L-encoded; multipart form-data, which you must use for file uploads; or plain text, rarely used.''',
     Code(L(0), ['<form action="/register" method="post" enctype="multipart/form-data">', '  <input name="email" type="email">     <!-- sent as email=... -->',
                 '  <input name="photo" type="file">      <!-- needs multipart -->', '  <button type="submit">Register</button>', '</form>'], 'form element', size=25, gap=38),
     T(5, 'enctype: [h:application/x-www-form-urlencoded] (default) · [h:multipart/form-data] (files) · text/plain', size=27, color='black'))
beat(p, '''And the most asked question in this chapter: G E T versus POST. G E T puts the data in the U R L, after the question mark, so it's visible, bookmarkable, cached, and saved in history, and the length is limited. Use it for searches and filters. POST puts the data in the request body: not in the U R L, no practical size limit, and it can carry files. Use it for logins, registrations and payments. But remember: POST is not encryption. Only H T T P S keeps the data secret.''',
     Tab(180, L(7) - 10, [330, 600, 610], 48, [['', 'GET', 'POST'], ['Data goes in', 'the URL: ?q=html&page=2', 'the request body'], ['Visible / bookmark', 'yes / yes', 'no / no'],
                                              ['Size limit', 'yes (URL length)', 'no practical limit; files OK'], ['Cached, in history', 'yes', 'no'],
                                              ['Use for', 'search, filters (reading)', 'login, register, payment (changing)']], color='blue', size=26),
     T(14, '[r:POST is not encryption]: only HTTPS keeps form data secret', size=29, color='black'),
     Stamp(1550, L(13) + 10, 'MOST ASKED', rot=-6))

p = page('Form Controls: A Real Registration Form', 9)
beat(p, '''Here's a real student registration form from our code folder. A fieldset groups the controls, with a legend as its title. Each label is connected to its input with for and i d: click the label, and the input gets focus, and screen readers announce it. Then inputs for name, email and mobile, a date picker, and a select drop-down with options.''',
     CodeFile(L(0) - 4, 'html/basics/form.html', 17, 35, size=22, gap=30, w=1010, label='form.html (lines 17-35)'),
     ImgW(1250, 250, 470, 'form_invalid.png'))
beat(p, '''Notice the validation on the right. These are built into H T M L 5, with no JavaScript. Required means it can't be empty. Minlength three. Type email checks for an at sign and a domain. And pattern takes a regular expression: here, a ten-digit Indian mobile number starting with six to nine. I typed bad values and pressed register: the browser blocked the form and showed red borders, from the C S S invalid selector, and a message.''',
     T(12, '[h:required] · [h:minlength]="3" · type="[h:email]" · [h:pattern]="[6-9][0-9]{9}"', x=180, y=L(12) + 20, size=28, color='black'),
     T(13, 'browser blocks the submit + CSS [h:input:invalid] shows red borders', x=180, y=L(13) + 20, size=28, color='green'),
     Stamp(1480, 110, 'TESTED', rot=-6))

p = page('HTML5 Input Types & Validation Attributes', 9)
beat(p, '''The rest of the form: radio buttons, where inputs with the same name form a group, so only one can be chosen; a number input with min, max and step; and a checkbox that's required. The submit button sends the form; type reset would clear it. H T M L 5 added many input types, and on phones each one opens the right keyboard: email shows the at key, tel shows a number pad.''',
     CodeFile(L(0) - 4, 'html/basics/form.html', 37, 45, size=23, gap=34, label='form.html (lines 37-45)'),
     Tab(180, L(7) - 20, [1540 // 4] * 4, 46, [['text, password', 'email, url, tel', 'number, range', 'date, time, datetime-local'],
                                                ['month, week', 'color, file', 'search, hidden', 'checkbox, radio, submit, reset']], color='blue', size=25, hdr=False))
beat(p, '''And the validation attributes to remember: required; min and max for numbers and dates; minlength and maxlength for text; step; pattern, with a regular expression; plus placeholder for a hint, autofocus, readonly, which can't be edited but is still sent, and disabled, which can't be edited and is not sent. But always validate again on the server, because anyone can switch off browser checks or send a request directly.''',
     T(10, '[h:required] · [h:min] [h:max] [h:step] · [h:minlength] [h:maxlength] · [h:pattern] · placeholder · autofocus', size=28, color='black'),
     T(11, '[h:readonly]: can\'t edit, still sent  ·  [h:disabled]: can\'t edit, [r:not sent]', size=28, color='black'),
     T(13, '[r:Always validate again on the server]: browser checks can be switched off', size=30, color='black'),
     Stamp(1550, L(12), 'EXAM TIP', rot=-6))

p = page('URL Encoding: Numerical', 9)
ENC = form_encoded()
beat(p, f'''How does form data travel? With the default enctype, the browser U R L-encodes it. Let's do it by hand for two fields: name equals Riya Sharma, and message equals: Hi, exclamation mark, fifty percent off, ampersand, more. The rules: pairs are joined with ampersands. Letters, digits and a few symbols stay as they are. A space becomes a plus. Every other character becomes a percent sign and its two-digit hexadecimal code.''',
     Tab(180, 236, [360, 360], 50, [['name', 'value'], ['name', 'Riya Sharma'], ['msg', 'Hi! 50% off & more']], color='blue', size=27),
     Tab(1000, 236, [220, 250, 250], 50, [['Char', 'ASCII (hex)', 'Encoded'], ['space', '20', '+'], ['!', '21', '%21'], ['%', '25', '%25'], ['&', '26', '%26']], color='black', size=27),
     T(6, 'Rules: pairs joined by [h:&] · letters, digits, - _ . ~ stay · space -> [h:+] · others -> [h:%XX] (hex code)', size=28, color='black'))
beat(p, f'''So name equals Riya plus Sharma. And the message: Hi, percent two one, plus, fifty, percent two five, plus, off, plus, percent two six, plus, more. Why encode the ampersand? Because a raw ampersand would start a new pair and break the data. And the percent sign itself must be encoded, because percent starts a code. I checked this exact string with Python's urlencode, which uses the same rules. With G E T, this goes after the question mark in the U R L; with POST, in the body.''',
     M(180, L(8), ENC, size=36, color='black'),
     HL(180 + 21.6 * 23, L(8) - 34, 21.6 * 3, 44, 'yellow'), HL(180 + 21.6 * 29, L(8) - 34, 21.6 * 3, 44, 'yellow'), HL(180 + 21.6 * 37, L(8) - 34, 21.6 * 3, 44, 'yellow'),
     T(10, 'Why encode [h:&]? A raw & would start a new pair. Why encode [h:%]? % starts a code.', size=29, color='black'),
     T(11, 'Checked with Python urllib.parse.urlencode: same string', size=28, color='green'),
     T(12, 'GET:  /register?' + H(ENC, 22) + '     POST: same string in the body', size=27, color='blue'),
     Stamp(1600, L(0) - 10, 'NUMERICAL', rot=-6))

# ===================================================================================== CH 10: HTML5
p = chapter(10, 'Chapter ten. H T M L 5: semantics, media and A P Is.')

p = page('Semantic HTML5 Layout', 10)
beat(p, '''Before H T M L 5, every page was built from divs, with names like div class header. H T M L 5 added semantic elements, whose names describe their meaning. Header for the top of a page or section. Nav for the main navigation links. Main for the main content, once per page. Section for a themed group of content, usually with a heading. Article for a self-contained piece that makes sense on its own, like a blog post or a product card. Aside for side content, and footer for the bottom.''',
     Box(180, 250, 880, 80, '<header>', 'blue', size=30, fill='sky'), Box(180, 345, 880, 60, '<nav>', 'blue', size=28, fill='sky'),
     Box(180, 420, 620, 330, None, 'green', fill='green'), T(0, '<main>', x=200, y=455, size=28, color='green'),
     Box(210, 475, 560, 120, '<section>', 'black', size=26, fill='yellow'), Box(210, 610, 270, 120, '<article>', 'black', size=26, fill='yellow'), Box(500, 610, 270, 120, '<article>', 'black', size=26, fill='yellow'),
     Box(820, 420, 240, 330, '<aside>', 'red', size=28, fill='pink'), Box(180, 765, 880, 70, '<footer>', 'blue', size=28, fill='sky'),
     Tab(1110, 250, [230, 380], 46, [['Tag', 'Meaning'], ['<header>', 'top of page/section'], ['<nav>', 'main navigation links'], ['<main>', 'main content (once)'],
                                    ['<section>', 'themed group + heading'], ['<article>', 'self-contained item'], ['<aside>', 'side content'], ['<footer>', 'bottom: copyright, links'],
                                    ['<figure>', 'image + <figcaption>'], ['<time>', 'machine-readable date']], color='blue', size=24))
beat(p, '''Why bother? Three reasons. Accessibility: screen readers let users jump straight to the nav or the main content. S E O: search engines understand your page better. And clean, readable code. Our portfolio project uses exactly this structure. A div still exists, for grouping with no meaning, just for styling.''',
     T(13, 'Why? [h:accessibility] (jump to nav/main) · [h:SEO] · readable code.  <div> = grouping with no meaning', size=28, color='black'),
     Stamp(1550, L(14) - 20, 'MOST ASKED', rot=-6))

p = page('HTML5 Audio, Video & Captions', 10)
beat(p, '''Before H T M L 5, video needed plug-ins like Flash. Now the video tag plays it directly. Controls shows play, pause and volume. You can list several source elements in different formats; the browser plays the first one it supports. Here, Chrome chose the WebM file. The track element adds captions from a web V T T file: important for deaf viewers, and for watching on mute. The text inside video shows only in very old browsers.''',
     CodeFile(L(0) - 4, 'html/basics/media.html', 9, 19, size=23, gap=33, w=1040, label='media.html (lines 9-19)'),
     ImgW(1290, 250, 430, 'media.png'),
     T(8, 'captions file intro.vtt:', x=180, y=L(8) - 6, size=27, color='black'),
     M(180, L(9) - 10, 'WEBVTT   00:00:00.000 --> 00:00:02.000   Welcome to the Web Club!', size=24, color='blue'))
beat(p, '''Useful attributes: controls, autoplay, loop, muted, and poster, an image shown before the video starts. Note that browsers block autoplay with sound, so autoplay usually needs muted. Formats: MP4 with H 264 plays everywhere; WebM and Ogg are open formats. For audio, MP3, Ogg and WAV. This demo page was tested in Chrome: the video loaded and both captions were read from the file.''',
     Tab(180, L(10) - 10, [300, 1240], 48, [['Attribute', 'Effect'], ['controls', 'play/pause/volume bar'], ['autoplay + muted', 'browsers block autoplay with sound'],
                                           ['loop · poster', 'repeat · image before playing'], ['formats', 'video: MP4 (H.264), WebM, Ogg · audio: MP3, Ogg, WAV']], color='black', size=25))

p = page('Canvas vs SVG', 10)
beat(p, '''H T M L 5 gives two ways to draw. Canvas is a rectangle of pixels that you draw on with JavaScript: get its 2 D context, set fillStyle, draw an arc for a circle, fillRect for a square. SVG, scalable vector graphics, describes shapes in markup: a circle element, a rect element. Both pictures look the same here, but they work very differently.''',
     CodeFile(L(0) - 4, 'html/basics/canvas_svg.html', 11, 25, size=22, gap=30, label='canvas_svg.html (lines 11-25)'),
     ImgW(180, 750, 620, 'canvas_svg.png'))
beat(p, '''Canvas is raster: it's just pixels, so zooming makes it blurry, and once drawn, the shapes are gone: there are no objects to click. It's fast for thousands of moving things: games, charts with lots of data, photo editing. SVG is vector: sharp at any size, each shape is part of the DOM, so you can style it with C S S and attach click events. It's great for logos, icons, maps and diagrams, but slows down with very many shapes.''',
     Tab(1000, L(9) + 6, [180, 260, 260], 44, [['', 'Canvas', 'SVG'], ['Type', 'raster (pixels)', 'vector (shapes)'], ['Zoom', 'blurry', 'always sharp'], ['In DOM?', 'no', 'yes: CSS, events'],
                                         ['Speed', 'many objects', 'few objects'], ['Use', 'games, big charts', 'logos, icons, maps']], color='blue', size=24),
     Stamp(1480, 110, 'COMPARE', rot=-6))

p = page('HTML5 APIs & Accessibility', 10)
beat(p, '''H T M L 5 also brought JavaScript A P Is that turned web pages into apps. Web storage: localStorage keeps data even after closing the browser, and sessionStorage until the tab closes: our to-do project uses localStorage. Geolocation gets the user's location, with permission. Drag and drop. Web workers run heavy JavaScript in the background. WebSockets give a two-way live connection for chat and games. The History A P I changes the U R L without reloading. And service workers make apps work offline.''',
     Tab(180, 236, [330, 1210], 48, [['API', 'What it does'], ['localStorage / sessionStorage', 'save data in the browser: forever / until the tab closes  (Project 2)'],
                                    ['Geolocation', 'user\'s location, only with permission'], ['Drag and Drop', 'draggable="true" + drag events'], ['Web Workers', 'run heavy JS in a background thread'],
                                    ['WebSockets', 'two-way live connection: chat, games, live scores'], ['History API', 'change the URL without reloading (single-page apps)'],
                                    ['Service Workers', 'offline apps, caching, push notifications (PWA)']], color='blue', size=25))
beat(p, '''Last, accessibility: making pages usable by everyone, including blind users with screen readers and people who can't use a mouse. The basics: alt text on images; labels for every input; semantic tags and headings in order; the lang attribute; enough colour contrast; and everything usable by keyboard. A R I A attributes fill gaps, like aria-label on an icon button. The standard to follow is W C A G, the Web Content Accessibility Guidelines; the current version is 2.2.''',
     T(10, '[h:Accessibility] (a11y): alt text · <label> for inputs · semantic tags · headings in order · lang', size=28, color='black'),
     T(11, 'colour contrast · works with keyboard only · [h:ARIA]: aria-label="Close" on an icon button', size=28, color='black'),
     T(12, 'Standard: [h:WCAG 2.2] (Web Content Accessibility Guidelines, W3C)', size=29, color='green'),
     Stamp(1550, L(13) + 10, 'MODERN', rot=-6))
