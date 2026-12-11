# ===================================================================================== CH 22: XML BASICS
p = chapter(22, 'Unit five: X M L and web services. Chapter twenty-two. X M L basics.')

p = page('What Is XML? Structure & Rules', 22)
beat(p, '''X M L means eXtensible Markup Language, a W 3 C standard from 1998. H T M L displays data; X M L stores and carries data. There are no fixed tags: you invent tags that describe your data, like student, name and C G P A, so the file describes itself. Here's our student file. Line one is the X M L declaration, the prolog. Line two links a D T D. Line three links an X S L style sheet. Then one root element, students, containing child elements, and attributes like i d and year.''',
     CodeFile(L(0) - 4, 'xml/students.xml', 1, 12, size=22, gap=30, w=880, label='students.xml (lines 1-12)'),
     T(0, '<- declaration (prolog)', x=1090, y=L(0) + 26, size=24, color='red'), T(0, '<- link to the DTD', x=1090, y=L(0) + 56, size=24, color='grey'),
     T(0, '<- processing instruction', x=1090, y=L(0) + 86, size=24, color='grey'), T(0, '<- root element', x=1090, y=L(0) + 116, size=24, color='red'),
     T(0, '<- attributes: id, year', x=1090, y=L(0) + 146, size=24, color='blue'), T(0, '<- child elements', x=1090, y=L(0) + 176, size=24, color='blue'))
beat(p, '''The rules of X M L are strict. One root element contains everything. Every start tag needs an end tag, or the empty form with a slash. Tags are case-sensitive. Elements must nest properly, closing in reverse order. Attribute values must be in quotes. Special characters use entities: ampersand-l-t for less-than, ampersand-a-m-p for ampersand. Comments look like H T M L comments. And a CDATA section holds text that shouldn't be parsed, like code.''',
     Tab(180, L(8) + 6, [770, 770], 40, [['Rule', 'Example'], ['exactly one root element', '<students> ... </students>'], ['every tag closed', '<email/> or <email></email>'],
                                         ['case-sensitive', '<Name> ≠ <name>'], ['proper nesting', '<b><i>..</i></b>'], ['attribute values in quotes', 'id="s101"'],
                                         ['entities for special chars', '&lt;  &gt;  &amp;  &quot;  &apos;'], ['CDATA: text that is not parsed', '<![CDATA[ if (a < b && c > d) ]]>']],
         color='blue', size=25))

p = page('Well-Formed vs Valid XML', 22)
beat(p, '''Two levels of correctness. Well-formed means the document follows X M L's syntax rules. Valid means it's well-formed and also follows a grammar, a D T D or an X M L schema. So every valid document is well-formed, but not every well-formed document is valid. Here's a broken file with four mistakes: an attribute value without quotes; name closed with a capital N; branch and C G P A overlapping; and the root never closed.''',
     CodeFile(L(0) - 4, 'xml/notwellformed.xml', 1, 6, size=24, gap=34, w=820, label='notwellformed.xml'),
     Box(1160, 250, 520, 300, None, 'blue', fill='sky'), T(0, 'well-formed', x=1190, y=300, size=28, color='blue'),
     Box(1300, 340, 330, 180, 'valid', 'green', size=30, fill='green'), T(0, 'valid ⊂ well-formed', x=1250, y=582, size=28, color='black'))
beat(p, '''The X M L parser xmllint stops with errors for each one: attribute value needs quotes, opening and ending tag mismatch for name, the overlapping branch and C G P A, and the unclosed root. Unlike H T M L, browsers don't fix X M L: one error and the whole document is rejected. That strictness is what makes X M L reliable for data.''',
     OutF(634, 'xml/wellformed.out.txt', 0, 8, size=21, gap=28, label='real output: xmllint'),
     Stamp(1550, 110, 'MOST ASKED', rot=-6))

p = page('Namespaces & XML vs HTML', 22)
beat(p, '''What if two X M L vocabularies use the same tag name, like title for a book and title for a movie? Namespaces solve this. Xmlns colon book binds the prefix book to a U R I; then book colon title and mov colon title are different elements. The U R I is just a unique name; nothing is downloaded from it. You've seen namespaces already: x s for X M L Schema and x s l for X S L T.''',
     CodeFile(L(0) - 4, 'xml/namespaces.xml', 1, 7, size=22, gap=32, label='namespaces.xml  (xmllint: well-formed)'))
beat(p, '''And the classic comparison. X M L carries data; H T M L displays it. X M L tags are user-defined; H T M L's are predefined. X M L is case-sensitive and strict; H T M L is forgiving. X M L is everywhere: configuration files, like the pom dot xml and web dot xml in our Java project; R S S feeds; S V G images; Office files, since a dot docx is zipped X M L; Android layouts; and SOAP web services.''',
     Tab(180, L(6) + 4, [380, 580, 580], 46, [['', 'XML', 'HTML'], ['Purpose', 'store + carry data', 'display data'], ['Tags', 'user-defined', 'predefined'],
                                             ['Rules', 'strict: case-sensitive, all closed', 'forgiving'], ['Errors', 'document rejected', 'browser fixes them']], color='blue', size=25),
     T(12, 'XML is used in: [h:pom.xml, web.xml] (our Java project) · RSS · SVG · .docx (zipped XML) · Android layouts · SOAP', size=27, color='black'),
     Stamp(1550, L(13), 'COMPARE', rot=-6))

# ===================================================================================== CH 23: DTD & XSD
p = chapter(23, 'Chapter twenty-three. D T D and X M L Schema.')

p = page('DTD: Document Type Definition', 23)
beat(p, '''A D T D defines the grammar: which elements and attributes are allowed, and in what order. Read our D T D line by line. Students contains one or more student, plus means one or more. Each student contains name, branch and C G P A, in that order, commas mean sequence; then email, question mark means optional; then skill, star means zero or more. Hash P C DATA means parsed text. A pipe would mean a choice.''',
     CodeFile(L(0) - 4, 'xml/students.dtd', 1, 9, size=24, gap=36, w=960, label='students.dtd'),
     Tab(1200, 236, [130, 390], 46, [['Symbol', 'Meaning'], [',', 'sequence (in order)'], ['|', 'choice (one of)'], ['?', 'optional (0 or 1)'], ['*', 'zero or more'], ['+', 'one or more'],
                                    ['#PCDATA', 'parsed text']], color='blue', size=25))
beat(p, '''Attributes are declared with ATTLIST. I d has type I D, a unique identifier, and hash REQUIRED: every student must have one. Year is an enumerated type, one to four, with the default three. Other attribute types: C DATA for plain text, I D REF to refer to an I D. Other defaults: hash IMPLIED for optional, and hash FIXED for a constant. A D T D can be internal, inside the DOCTYPE, or external, a separate file with SYSTEM, as here, or PUBLIC for well-known standards. Entities define reusable text, like a company name.''',
     Tab(180, L(8), [760, 780], 46, [['Attribute types', 'Defaults'], ['CDATA: any text', '#REQUIRED: must be given'], ['ID / IDREF: unique id / reference', '#IMPLIED: optional'],
                                    ['(1|2|3|4): enumerated', '#FIXED "x": constant · "3": default value']], color='black', size=25),
     Code(L(12) + 10, ['<!DOCTYPE students [ <!ELEMENT students (student+)> ... ]>   <!-- internal DTD -->', '<!ENTITY uni "Pondicherry University">   <!-- use as &uni; -->'],
          'internal DTD + entity', size=24, gap=36))

p = page('XML Schema (XSD)', 23)
beat(p, '''X M L Schema, or X S D, is the modern way to define X M L grammar, and it's written in X M L itself. A complex type has child elements or attributes: student type is a sequence of name, branch, C G P A, an optional email with minOccurs zero, and any number of skills with maxOccurs unbounded. Attributes get real types: the i d is an x s I D and required; year is a positive integer with default three.''',
     CodeFile(L(0) - 4, 'xml/students.xsd', 11, 21, size=21, gap=29, label='students.xsd (lines 11-21)'))
beat(p, '''Simple types hold just text, and can be restricted with facets. Branch type allows only C S E, I T or E C E: an enumeration. C G P A type is a decimal from zero to ten, with minInclusive and maxInclusive. Other facets: pattern for a regular expression, length, minLength and maxLength. Built-in types include string, decimal, integer, boolean and date. This is what D T Ds can't do: a D T D can't say C G P A must be a number up to ten.''',
     CodeFile(L(7) - 4, 'xml/students.xsd', 23, 33, size=21, gap=29, w=1200, label='students.xsd (lines 23-33)'),
     T(0, 'facets:', x=1420, y=L(7) + 20, size=26, color='black'), T(0, 'enumeration', x=1420, y=L(8) + 10, size=25, color='blue'), T(0, 'min/maxInclusive', x=1420, y=L(9), size=25, color='blue'),
     T(0, 'pattern, length', x=1420, y=L(10) - 10, size=25, color='blue'), T(0, 'types: xs:string,', x=1420, y=L(11) + 10, size=25, color='black'),
     T(0, 'decimal, integer,', x=1420, y=L(12), size=25, color='black'), T(0, 'boolean, date', x=1420, y=L(13) - 10, size=25, color='black'))

p = page('Validation Output & DTD vs XSD', 23)
beat(p, '''Let's validate for real with xmllint. Our student file validates against the D T D. The schema version validates against the X S D. Then a bad file: Kiran Das with branch MECH and C G P A eleven point two. It's well-formed, but invalid: the schema rejects MECH because it's not in the enumeration, and eleven point two because it's greater than the maximum of ten. The line numbers point to the exact problems.''',
     CodeFile(L(0) - 4, 'xml/invalid.xml', 2, 7, size=22, gap=30, w=700, label='invalid.xml'),
     OutF(L(0) - 4, 'xml/validation.out.txt', 0, 9, size=17, gap=22, x=920, w=800, wrap=74, label='real output: xmllint'))
beat(p, '''And the most asked comparison: D T D versus X S D. A D T D has its own syntax; an X S D is written in X M L. A D T D has almost no data types, everything is text; X S D has dozens, with restrictions. D T D can't handle namespaces well; X S D supports them. And D T D can't say minimum or maximum occurrences except zero, one or many; X S D can set exact numbers. D T D still has one trick X S D lacks: entities.''',
     Tab(180, L(8), [380, 580, 580], 44, [['', 'DTD', 'XML Schema (XSD)'], ['Syntax', 'its own', 'XML'], ['Data types', 'text only (#PCDATA)', 'string, decimal, date, ... + facets'],
                                              ['Namespaces', 'poor support', 'full support'], ['Occurrences', '?, *, + only', 'minOccurs / maxOccurs: any number'], ['Entities', 'yes', 'no']],
         color='blue', size=24),
     Stamp(1550, 110, 'MOST ASKED', rot=-6))

# ===================================================================================== CH 24: DOM, SAX, XPATH, XSLT
p = chapter(24, 'Chapter twenty-four. D O M and SAX parsers, X Path and X S L T.')

p = page('DOM Parser in Java', 24)
beat(p, '''Programs read X M L with a parser. There are two main kinds. A DOM parser loads the whole document into memory as a tree, the same DOM idea as in the browser. Then you can jump anywhere, read, change and even write it back. In Java: a DocumentBuilder parses the file into a Document; getElementsByTagName returns all student elements; then for each one, read its attribute, its name and C G P A, and count its skills.''',
     CodeFile(L(0) - 4, 'xml/DomParse.java', 6, 19, size=20, gap=27, label='DomParse.java (lines 6-19)'))
beat(p, '''Running it with Java twenty-one: the root is students, there are three students, and each line shows the I D, name, C G P A and number of skills. Riya has two skills, Arjun one, and Meera three. DOM is simple and powerful, but the whole file sits in memory, so for a huge file of several gigabytes, it's slow or runs out of memory.''',
     OutF(L(8) + 10, 'xml/DomParse.out.txt', 0, 4, size=24, gap=36, w=900, label='real output: java DomParse'),
     T(0, '[h:DOM]: whole tree in memory', x=1150, y=L(9), size=28, color='black'), T(0, 'random access · can modify', x=1150, y=L(10), size=28, color='green'),
     T(0, 'big files -> lots of memory', x=1150, y=L(11), size=28, color='red'))

p = page('SAX Parser & the Event Count Numerical', 24)
beat(p, '''A SAX parser works differently: it reads the file as a stream and fires events: start element, characters, end element. You write a handler with methods for these events. Nothing is stored unless you store it, so memory use stays tiny even for huge files. But it reads only forward, once: you can't jump back or modify. Our handler prints each student's i d and name, counts events, and adds up the C G P As.''',
     CodeFile(L(0) - 4, 'xml/SaxParse.java', 9, 28, size=18, gap=23, w=1300, label='SaxParse.java (lines 9-28)'))
beat(p, '''A small numerical: why forty-two events? Count the elements: one students, three student, three each of name, branch and C G P A, which is nine, two emails, and six skills: twenty-one elements. Each element fires a start and an end event: forty-two. And the average C G P A: nine point one plus eight point four plus nine point six, twenty-seven point one, divided by three: nine point oh three. The output matches.''',
     OutF(L(9) + 30, 'xml/SaxParse.out.txt', 0, 7, size=19, gap=24, w=700, label='real output: java SaxParse'),
     T(0, 'elements = 1 + 3 + 3×3 + 2 + 6 = [h:21]', x=950, y=L(10) + 10, size=27, color='black'), T(0, 'start + end each -> 21 × 2 = [h:42] events', x=950, y=L(11) + 10, size=27, color='black'),
     T(0, 'avg = (9.1 + 8.4 + 9.6) / 3 = 27.1 / 3 = [h:9.03]', x=950, y=L(12) + 10, size=27, color='black'),
     Tab(950, L(13), [180, 300, 290], 40, [['', 'DOM', 'SAX'], ['Memory', 'whole tree', 'tiny (stream)']], color='blue', size=23),
     Stamp(1600, 110, 'NUMERICAL', rot=-6))

p = page('XPath Numerical', 24)
XP = [l.split('=>') for l in out('xml/xpath.out.txt')]
beat(p, '''X Path is a language for selecting parts of an X M L document, like file paths. A single slash goes down one level from the root; double slash searches at any depth. At sign selects an attribute. Square brackets hold a condition, or a position: one is the first, last brackets is the last. Text brackets gets the text inside. And there are functions: count, sum, and more.''',
     Tab(180, 236, [300, 560, 300, 380], 46, [['Path', 'Meaning', 'Path', 'Meaning'], ['/students', 'root element', '@id', 'attribute id'], ['//cgpa', 'cgpa anywhere', '[cgpa > 9]', 'condition'],
                                             ['.  ..', 'this node, parent', '[1]  [last()]', 'first, last'], ['text()', 'the text inside', 'count() sum()', 'functions']], color='blue', size=25))
beat(p, '''Now predict each answer from our student file, then check against xmllint. C S E students' names: Riya Sharma and Meera Iyer. Count of students: three. Students with C G P A over nine: s one oh one and s one oh three. Sum of C G P As divided by count: nine point oh three three three. The last student's name: Meera Iyer. And the total number of skills: two plus one plus three, six.''',
     Tab(180, L(6), [700, 840], 46, [['XPath expression', 'xmllint result']] + [[a.strip(), b.strip()] for a, b in XP], color='black', size=25,
         fills={(i, 1): 'green' for i in range(1, len(XP) + 1)}),
     T(14, 'avg = (9.1 + 8.4 + 9.6) / 3 = [h:9.0333] · skills = 2 + 1 + 3 = [h:6]', size=28, color='black'),
     Stamp(1600, 110, 'NUMERICAL', rot=-6))

p = page('XSLT: Transform XML into HTML', 24)
beat(p, '''X S L T transforms X M L into another format, usually H T M L. A template matches the root. Inside, you write the output H T M L. For-each loops over every student; sort orders them by C G P A, as numbers, descending. Value-of inserts a value: the i d attribute, the name, the branch. An if adds a green bold style when the C G P A is nine or more. And count skill gives the number of skills.''',
     CodeFile(L(0) - 4, 'xml/students.xsl', 12, 26, size=20, gap=26, w=1180, label='students.xsl (lines 12-26)'))
beat(p, '''Running the transformation in Java gave this H T M L table. Meera is first with nine point six, then Riya, then Arjun; the two C G P As above nine are green and bold. A browser can also apply it directly through the X M L stylesheet line in the X M L file. X S L T uses X Path inside every select.''',
     ImgW(180, L(8) + 20, 560, 'xslt_output.png'),
     CodeFile(L(8) + 22, 'xml/XsltRun.java', 8, 11, size=17, gap=23, x=800, w=920, label='XsltRun.java (lines 8-11): real output "students.html written"'),
     T(0, 'browser way: <?xml-stylesheet type="text/xsl" href="students.xsl"?>', x=800, y=L(11) + 10, size=24, color='blue'),
     T(0, 'XSLT elements: template · for-each · sort · if · choose · value-of', x=800, y=L(12) + 10, size=24, color='black'))

# ===================================================================================== CH 25: WEB SERVICES
p = chapter(25, 'Chapter twenty-five. Web services: SOAP and REST.')

p = page('Web Services: SOAP, WSDL & UDDI', 25)
beat(p, '''A web service lets programs talk to programs over the web, whatever language they're written in: a Java app can call a P H P service. The classic standard is SOAP. A SOAP message is X M L: an envelope, an optional header for things like security, and a body with the actual call, here, get student with an I D. It usually travels over H T T P POST.''',
     Card(L(0), ['<soap:Envelope xmlns:soap="http://www.w3.org/2003/05/soap-envelope">', '  <soap:Header> <!-- optional: security, transactions --> </soap:Header>',
                 '  <soap:Body>', '    <getStudent xmlns="https://example.com/students"><id>s101</id></getStudent>', '  </soap:Body>', '</soap:Envelope>'],
          'example SOAP request', size=23, gap=34, fill='grey', color='black', lab_color='green'))
beat(p, '''Two companions. W S D L, Web Services Description Language, is an X M L file that describes the service: its operations, their input and output messages, the data types, and the address. Tools can generate client code from it. U D D I was a registry where services were published and found; it's rarely used now. The classic triangle: the provider publishes its W S D L in the registry, the requester finds it, then binds and calls the provider with SOAP.''',
     Box(760, L(6) + 10, 340, 90, 'Registry (UDDI)', 'black', size=26, fill='yellow'), Box(240, L(9) + 20, 340, 90, 'Requester', 'blue', size=28, fill='sky'),
     Box(1280, L(9) + 20, 340, 90, 'Provider', 'green', size=28, fill='green'),
     Arr(1300, L(9) + 16, 1080, L(6) + 104, 'green', '1. publish WSDL', lx=80, ly=0), Arr(560, L(9) + 16, 780, L(6) + 104, 'blue', '2. find', lx=-60, ly=0),
     Arr(584, L(10) + 10, 1276, L(10) + 10, 'red', '3. bind + call (SOAP over HTTP)', ly=-16),
     T(14, '[h:WSDL] describes: operations · messages · types · binding · address   [h:UDDI]: registry (rarely used today)', size=26, color='black'))

p = page('REST: Principles & HTTP Methods', 25)
beat(p, '''REST, Representational State Transfer, was described by Roy Fielding in 2000. It's not a protocol but a style, using plain H T T P. Everything is a resource with its own U R L, like slash A P I slash students. H T T P methods are the actions: GET reads, POST creates, PUT updates, DELETE deletes: that's CRUD. Requests are stateless: each one carries everything needed. Responses are representations, usually JSON, and can be cached.''',
     T(0, 'REST constraints: [h:client-server] · [h:stateless] · [h:cacheable] · [h:uniform interface] (resources + URLs) · layered system', size=27, color='black', y=L(0) + 10),
     Tab(180, L(1) + 10, [220, 470, 380, 470], 46, [['Method', 'URL', 'CRUD', 'Success status'], ['GET', '/api/students', 'Read all', '200 OK'], ['GET', '/api/students/:id', 'Read one', '200 OK (404 if missing)'],
                                                   ['POST', '/api/students', 'Create', '201 Created'], ['PUT', '/api/students/:id', 'Update', '200 OK'], ['DELETE', '/api/students/:id', 'Delete', '204 No Content']],
         color='blue', size=25))
beat(p, '''These are exactly the routes of our Express A P I in chapter thirty-six, and the automated test, run on GitHub with a real MongoDB, passed all twelve checks: create gives two oh one, invalid data gives four hundred, delete gives two oh four, and a deleted student then gives four oh four. Good REST design: use nouns, not verbs, in U R Ls; plural names; and the right status codes.''',
     OutF(L(8) + 4, 'node/api/test_api.out.txt', 0, 13, size=16, gap=21, w=640, label='real output: test_api.sh (GitHub Actions)'),
     T(0, 'Good REST design:', x=900, y=L(9), size=28, color='black'), T(0, '[g:GET /api/students/7]', x=900, y=L(10), size=27, color='black'),
     T(0, '[r:GET /getStudent?id=7]  (verb in URL)', x=900, y=L(11), size=27, color='black'), T(0, 'nouns · plural · right status codes', x=900, y=L(12), size=27, color='green'),
     Stamp(1550, L(13), 'TESTED', rot=-6))

p = page('SOAP vs REST & XML vs JSON Numerical', 25)
XB, JB, JS = xml_json_sizes()
beat(p, '''The comparison. SOAP is a protocol with strict rules; REST is an architectural style. SOAP uses only X M L; REST can use JSON, X M L or anything. SOAP has built-in standards for security and transactions, so it's still used in banking and enterprise systems. REST is simpler, faster and cache-friendly, so it powers most public A P Is today, mobile apps and web apps.''',
     Tab(180, 236, [330, 600, 610], 46, [['', 'SOAP', 'REST'], ['What', 'protocol', 'architectural style'], ['Format', 'XML only', 'JSON, XML, text...'], ['Transport', 'HTTP, SMTP, ...', 'HTTP'],
                                        ['Contract', 'WSDL', 'OpenAPI (optional)'], ['Caching', 'hard', 'easy (GET)'], ['Used in', 'banking, enterprise', 'most web + mobile APIs']], color='blue', size=25),
     Stamp(1550, 110, 'MOST ASKED', rot=-6))
beat(p, f'''Now a numerical: the same three students as X M L and as JSON. I converted our X M L file to compact JSON with Python, removing all extra whitespace from both. X M L: {XB} bytes. JSON: {JB} bytes. JSON is {XB - JB} bytes smaller: {XB - JB} divided by {XB} is about thirty-two percent. Why? X M L repeats every tag name twice, opening and closing. JSON names each key once, and arrays need no wrapper tags. That, plus native parsing in JavaScript, is why JSON won for web A P Is.''',
     T(9, f'Same 3 students, whitespace removed:   XML = [h:{XB} bytes]   JSON = [h:{JB} bytes]', size=29, color='black'),
     T(10, f'saving = ({XB} − {JB}) / {XB} = {XB - JB} / {XB} ≈ [h:{100 * (XB - JB) / XB:.0f}%] smaller', size=29, color='black'),
     M(180, L(11) + 10, '<name>Riya Sharma</name>   (24 bytes)    vs    "name":"Riya Sharma"   (20 bytes)', size=24, color='blue'),
     T(13, 'XML: every tag name twice · JSON: each key once, no wrapper tags · JSON.parse() is built in', size=28, color='green'),
     Stamp(1600, L(9) - 30, 'NUMERICAL', rot=-6))
