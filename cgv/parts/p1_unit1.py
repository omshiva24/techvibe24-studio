# ===================================================================================== CH 1: BASICS
p = chapter(1, 'Unit one. Chapter one. Computer graphics basics.')

p = page('What Is Computer Graphics?', 1)
beat(p, '''Computer graphics means creating, storing and changing pictures using a computer. Every image on your screen, from a button to a movie, is computer graphics.
Multimedia means combining text, images, sound, animation and video together, and computer graphics is its visual part.''',
     T(0, 'Computer graphics = [h:creating, storing and changing pictures] with a computer', size=35, color='black'),
     T(1, 'Multimedia = text + images + audio + animation + video together', size=34))
beat(p, '''A screen is a grid of tiny dots called pixels, short for picture elements. Resolution is the number of pixels: for example, nineteen twenty by ten eighty means nineteen twenty columns and ten eighty rows.
Aspect ratio is width divided by height: nineteen twenty by ten eighty is sixteen by nine.''',
     *PixGrid(1240, 330, 34, (0, 11), (0, 7), pix=[(x, y) for x in range(2, 10) for y in range(2, 6) if (x - 5.5) ** 2 / 16 + (y - 3.5) ** 2 / 4 <= 1], num=False)[0],
     T(3, '[h:Pixel] = picture element, the smallest dot on the screen', size=33, color='black'),
     T(4, '[h:Resolution] = columns × rows   e.g. 1920 × 1080', size=33, color='black'),
     T(5, '[h:Aspect ratio] = width / height = 1920 / 1080 = 16 : 9', size=33, color='black'))
beat(p, '''The colours of all pixels are stored in a memory called the frame buffer, or refresh buffer. The number of bits for each pixel is the bit depth, or bits per pixel.
With n bits per pixel, we can show two to the n colours. One bit gives black and white. Eight bits give two hundred and fifty-six colours. Twenty-four bits give over sixteen million: true colour.''',
     T(7, '[h:Frame buffer]: memory that stores the colour of every pixel', size=33, color='black'),
     T(8, 'n bits per pixel  ->  [h:2ⁿ colours]:  1 bit = 2,  8 bits = 256,  24 bits = 1,67,77,216 (true colour)', size=31, color='black'))
beat(p, '''There are two kinds of computer graphics. In interactive graphics, the user controls the picture, like in a game or a design tool. In passive, or non-interactive graphics, the user only watches, like a TV advertisement.''',
     Tab(180, L(10), [380, 560, 560], 56, [['', 'Interactive', 'Passive (non-interactive)'], ['User', 'controls the picture', 'only watches'],
                                         ['Examples', 'games, CAD, flight simulator', 'TV ads, movies, screen savers']], color='blue', size=30))

# ===================================================================================== CH 2: APPLICATIONS
p = chapter(2)

p = page('Applications of Computer Graphics', 2)
APPS = [('Computer-aided design (CAD)', 'cars, buildings, circuits drawn and tested on screen'),
        ('Presentation graphics', 'charts and graphs in reports and slides'),
        ('Computer art', 'digital painting, logos, posters'),
        ('Entertainment', 'movies, cartoons, video games, special effects'),
        ('Education and training', 'simulators for pilots, drivers, surgeons'),
        ('Visualisation', 'turning huge data into pictures: weather, science, medicine'),
        ('Image processing', 'improving photos, CT and MRI scans, satellite images'),
        ('Graphical user interfaces', 'windows, icons, menus, the mouse pointer')]
beat(p, '''Computer graphics is used almost everywhere. Here are the eight main application areas that exams ask about. First, computer-aided design, or CAD: engineers design cars, buildings and circuits on screen, and test them before building anything.
Second, presentation graphics: charts and graphs. Third, computer art. Fourth, entertainment: movies, cartoons and games.''',
     *[x for i, (a, b) in enumerate(APPS[:4]) for x in (T(2 * i, f'{i + 1}. {a}', size=34, font='bold', color='black'), T(2 * i + 1, b, x=240, size=30, color='blue'))])
beat(p, '''Fifth, education and training, using simulators: a pilot can practise landing a plane without any danger. Sixth, visualisation: turning huge amounts of data into pictures, like weather maps.
Seventh, image processing: improving photos and medical scans. And eighth, graphical user interfaces: the windows, icons and menus you use every day.''',
     *[x for i, (a, b) in enumerate(APPS[4:]) for x in (T(0, f'{i + 5}. {a}', x=1000, y=L(2 * i), size=34, font='bold', color='black'), T(0, b, x=1060, y=L(2 * i + 1), size=26, color='blue'))],
     Stamp(1500, L(9), '5 MARKS', rot=-6))

# ===================================================================================== CH 3: DISPLAY DEVICES
p = chapter(3)

p = page('The Cathode Ray Tube (CRT)', 3)
beat(p, '''The classic display device is the cathode ray tube, or C R T, used in old TVs and monitors. At the back, an electron gun has a heated cathode that releases electrons. A control grid sets how many electrons pass, which sets the brightness.''',
     Box(200, 420, 170, 110, 'Electron gun', 'blue', size=26, fill='sky'),
     T(0, 'heated cathode + control grid', x=180, y=580, size=26, color='grey'),
     Box(440, 430, 150, 90, 'Focusing', 'blue', size=26), Box(660, 405, 230, 140, 'Deflection', 'blue', size=26), T(0, 'plates / coils', x=690, y=520, size=24, color='blue'),
     Ln([(930, 330), (1500, 250), (1500, 700), (930, 620), (930, 330)], 'black', 4),
     Ln([(1500, 250), (1500, 700)], 'green', 10),
     T(0, 'phosphor-coated screen', x=1320, y=760, size=28, color='green'))
beat(p, '''Next, a focusing system squeezes the electrons into a thin beam. Then deflection plates, or magnetic coils, bend the beam up, down, left or right, to point it at any spot on the screen.
The screen is coated with phosphor. When the beam hits it, that spot glows.''',
     Arr(372, 475, 436, 475, 'red'), Arr(592, 475, 656, 475, 'red'), Arr(892, 475, 1495, 360, 'red', curve=.05),
     T(0, 'electron beam', x=1000, y=380, size=28, color='red'),
     Ell(1480, 345, 30, 30, None, 'red', fill='yellow'), T(0, 'glowing spot', x=1530, y=370, size=26, color='red'))
beat(p, '''The glow fades quickly. The time for the glow to drop to one tenth of its original brightness is called persistence. So the picture must be redrawn again and again, many times a second. This is called refreshing, and the refresh rate is usually sixty hertz or more.
If the refresh rate is too low, the picture flickers.''',
     T(13, '[h:Persistence]: time for the glow to fall to 1/10 of its brightness  ·  [h:Refresh rate]: redraws per second (≥ 60 Hz)', size=29, color='black'),
     T(14, 'low refresh rate -> [r:flicker]', size=30, color='blue'))

p = page('Colour CRT and Flat Panels', 3)
beat(p, '''Colour C R Ts use two methods. Beam penetration uses two phosphor layers, red and green. Slow electrons light only the outer red layer, fast electrons reach the inner green layer, and in between we get orange and yellow. Only four colours, so it was used in random scan systems.''',
     T(0, '[h:Beam penetration]: red + green phosphor layers; beam speed picks the colour (only 4 colours)', size=31, color='black'))
beat(p, '''The shadow mask method is used in colour TVs. Each pixel has three phosphor dots, red, green and blue, in a triangle. There are three electron guns, and a metal plate with tiny holes, the shadow mask, makes sure each gun's beam hits only its own colour dot.
By changing the strength of the three beams, we can mix millions of colours.''',
     T(2, '[h:Shadow mask]: 3 guns (R, G, B) + a mask with tiny holes; each beam hits only its own dot', size=31, color='black'),
     *[Ell(300 + dx, 470 + dy, 46, 46, None, 'black', fill=c) for dx, dy, c in [(0, 0, '#e53935'), (52, 0, '#43a047'), (26, 44, '#1e88e5')]],
     T(0, 'one pixel = R G B dot triad', x=430, y=520, size=28, color='grey'))
beat(p, '''Flat panel displays are thin and light. Emissive displays make their own light: plasma panels and L E Ds. Non-emissive displays don't make light; they control light from behind. The liquid crystal display, or L C D, is the main example: liquid crystals twist light so that it passes or is blocked at each pixel.''',
     Tab(180, L(8), [380, 600, 600], 56, [['Display', 'How it works', 'Type'], ['Plasma', 'gas cells glow when voltage is applied', 'emissive'],
                                         ['LED / OLED', 'each pixel is a light-emitting diode', 'emissive'], ['LCD', 'liquid crystals block or pass a backlight', 'non-emissive']],
         color='blue', size=29))

# ===================================================================================== CH 4: RASTER VS RANDOM SCAN
p = chapter(4)

p = page('Raster Scan System', 4)
beat(p, '''In a raster scan system, the beam sweeps the whole screen, one row at a time, from left to right and top to bottom, like reading a book. Each row is a scan line. At the end of a row, the beam returns to the left: horizontal retrace. At the bottom, it returns to the top: vertical retrace.''',
     *[Arr(240, 300 + 50 * k, 840, 300 + 50 * k, 'blue') for k in range(7)],
     *[Ln([(840, 300 + 50 * k), (240, 350 + 50 * k)], 'red', 2) for k in range(6)],
     Arr(840, 600, 250, 290, 'green', curve=.25),
     T(0, 'scan lines', x=880, y=340, size=28, color='blue'), T(0, 'horizontal retrace', x=880, y=400, size=28, color='red'),
     T(0, 'vertical retrace', x=880, y=460, size=28, color='green'))
beat(p, '''The picture is stored as pixel colours in the frame buffer. A video controller reads the frame buffer row by row and controls the beam. Every pixel is drawn whether it's part of the picture or not.
Raster scan is great for realistic pictures with shading and colour, which is why every modern screen uses it.''',
     *Flow(240, 700, ['CPU', 'Frame buffer', 'Video controller', 'Monitor'], w=300, h=74, gap=80, size=30, fill='sky'),
     T(14, 'Raster: whole screen, row by row; picture stored as [h:pixels] in the frame buffer', size=31, color='black'))
beat(p, '''Some systems use interlacing: first draw the odd scan lines, then the even ones. Each pass takes half the time, so the screen looks refreshed twice as often, which reduces flicker at low refresh rates.''',
     T(0, 'Interlacing: odd lines, then even lines', x=1250, y=L(5), size=28, color='black'), T(0, '-> less flicker', x=1250, y=L(6), size=28, color='green'))

p = page('Random Scan System', 4)
beat(p, '''In a random scan system, also called vector or calligraphic display, the beam moves only where the picture is, drawing one line at a time, in any order. The picture is stored as a list of line drawing commands, called the display file or display list.''',
     Ln([(300, 600), (500, 300), (700, 600), (300, 600)], 'blue', 5), Ln([(800, 400), (1100, 550)], 'blue', 5),
     T(0, 'beam draws only the lines', x=280, y=680, size=28, color='grey'),
     Code(L(0), ['MOVE 300, 600', 'LINE 500, 300', 'LINE 700, 600', 'LINE 300, 600', 'MOVE 800, 400', 'LINE 1100, 550'], label='DISPLAY FILE', x=1250, w=420, size=26))
beat(p, '''A display processor reads the display file and draws each line. Lines are perfectly smooth, with no stair steps, and the drawing is fast for line drawings. But random scan can't show realistic shaded scenes, and too many lines cause flicker.''',
     T(12, 'Random scan: only the lines, smooth; picture stored as a [h:display file] of commands', size=31, color='black'))

p = page('Raster vs Random Scan', 4)
beat(p, '''This comparison table is one of the most asked questions in unit one.''',
     Tab(180, 236, [380, 600, 600], 56, [['', 'Raster scan', 'Random scan (vector)'], ['Beam moves', 'whole screen, row by row', 'only along the lines'],
                                         ['Stored as', 'pixels in the frame buffer', 'commands in a display file'], ['Picture', 'realistic, shaded, coloured', 'line drawings only'],
                                         ['Lines', 'jagged (stair steps)', 'smooth'], ['Resolution', 'lower', 'higher'], ['Refresh', '60 to 80 frames/s, fixed', '30 to 60 frames/s, depends on lines'],
                                         ['Cost', 'cheaper', 'costly'], ['Used in', 'TVs, monitors, phones', 'old CAD, pen plotters']], color='blue', size=29),
     Stamp(1550, L(11), 'MOST ASKED', rot=-6))

p = page('Frame Buffer Numericals', 4)
fb, fbm, ncol = frame_buffer(1024, 768, 24); fb2, _, nc2 = frame_buffer(640, 480, 8)
beat(p, f'''Now the numericals. Frame buffer size equals resolution times bits per pixel. Divide by eight to get bytes.
Example: a system with resolution ten twenty-four by seven sixty-eight and twenty-four bits per pixel. Ten twenty-four times seven sixty-eight is seven lakh eighty-six thousand four hundred and thirty-two pixels. Times twenty-four bits, divided by eight, is about twenty-three lakh fifty-nine thousand bytes: exactly two point two five megabytes.''',
     T(0, '[h:Frame buffer size = width × height × bits per pixel / 8]  bytes', size=36, color='black'),
     T(2, '1024 × 768, 24 bits:', size=34, color='red'),
     T(3, f'1024 × 768 = 7,86,432 pixels × 24 / 8 = {fb:,} bytes = [h:{fbm:g} MB]', x=220, size=33),
     T(4, f'colours = 2²⁴ = {ncol:,}', x=220, size=33))
beat(p, f'''Another: six forty by four eighty with eight bits per pixel. That's three lakh seven thousand two hundred bytes, about three hundred kilobytes, and two hundred and fifty-six colours.''',
     T(6, '640 × 480, 8 bits:', size=34, color='red'),
     T(7, f'640 × 480 × 8 / 8 = {fb2:,} bytes ≈ 300 KB,  colours = 2⁸ = {nc2}', x=220, size=33))
beat(p, f'''How fast must each pixel be read? At sixty frames a second, the system reads seven lakh eighty-six thousand pixels sixty times every second. So the time per pixel is one divided by ten twenty-four times seven sixty-eight times sixty: about twenty-one nanoseconds, if we ignore the retrace time.''',
     T(9, 'Time per pixel (60 Hz, 1024 × 768):', size=34, color='red'),
     T(10, f'1 / (1024 × 768 × 60) s = [h:{pixel_time_ns(1024, 768, 60):.1f} ns]   (ignoring retrace)', x=220, size=33))
beat(p, '''A trick for memory: a colour lookup table. The frame buffer stores only a small index per pixel, for example eight bits, and the table maps each index to a full twenty-four bit colour. We get two fifty-six colours at a time, chosen from sixteen million, using a small frame buffer.''',
     T(12, '[h:Lookup table]: 8-bit index per pixel -> table of 256 entries × 24 bits -> 256 colours from 16.7 million', size=29, color='black'))

# ===================================================================================== CH 5: INPUT DEVICES
p = chapter(5)

p = page('Graphics Input Devices', 5)
DEV = [('Keyboard', 'text and commands; arrow keys move the cursor'), ('Mouse', 'moves the cursor; buttons to select'),
       ('Trackball / spaceball', 'ball rotated by hand; spaceball gives 6 degrees of freedom for 3D'),
       ('Joystick', 'a stick tilted to move the cursor; games, simulators'), ('Data glove', 'sensors in a glove track hand and finger movement (VR)'),
       ('Digitizer / graphics tablet', 'a pen on a tablet gives exact x, y positions; for drawing'),
       ('Image scanner', 'converts a paper picture into a digital image'), ('Touch panel', 'select by touching the screen: optical, resistive, capacitive'),
       ('Light pen', 'pen-shaped; detects light from the screen to pick a point'), ('Voice system', 'spoken commands are recognised')]
beat(p, '''Input devices let us give data and commands to a graphics system. The keyboard enters text and commands. The mouse moves the cursor. A trackball is a ball you rotate with your hand, and a spaceball allows six degrees of freedom for 3D.
A joystick is tilted to move the cursor. A data glove tracks your hand and fingers, for virtual reality.''',
     Tab(180, 236, [470, 1100], 56, [['Device', 'What it does']] + [list(d) for d in DEV[:5]], color='blue', size=29))
beat(p, '''A digitizer, or graphics tablet, gives exact positions using a pen, used by artists and engineers. A scanner turns paper pictures into digital images. A touch panel lets you select by touching the screen. A light pen detects the light from a spot on the screen.
And voice systems accept spoken commands.''',
     Tab(180, 236 + 56 * 6 + 20, [470, 1100], 56, [list(d) for d in DEV[5:]], color='blue', size=29, hdr=False))

p = page('Logical Input Devices', 5)
beat(p, '''Graphics standards group input by what it gives the program, not by the hardware. These are the six logical input devices. Locator gives a position, x and y. Stroke gives a sequence of positions. String gives text.
Valuator gives a number, like a slider. Choice selects from a menu. And pick selects an object on the screen.''',
     Tab(180, 236, [300, 560, 600], 58, [['Logical device', 'Gives the program', 'Example'], ['Locator', 'one position (x, y)', 'mouse click'],
                                         ['Stroke', 'a sequence of positions', 'drawing with a tablet'], ['String', 'text', 'keyboard'],
                                         ['Valuator', 'a number', 'slider, dial'], ['Choice', 'a menu option', 'button, menu'], ['Pick', 'an object on screen', 'light pen, mouse']],
         color='blue', size=30),
     Stamp(1550, L(9), 'EXAM: 6 TYPES', rot=-6))

# ===================================================================================== CH 6: SOFTWARE & STANDARDS
p = chapter(6, 'Chapter six. Graphics software and standards.')

p = page('Graphics Software', 6)
beat(p, '''There are two kinds of graphics software. Special purpose packages are made for people who are not programmers: Photoshop, AutoCAD, Blender. General programming packages give a library of functions for programmers: OpenGL, DirectX, Vulkan.''',
     T(0, '[h:Special purpose]: for non-programmers  e.g. Photoshop, AutoCAD, Blender, CorelDRAW', size=32, color='black'),
     T(1, '[h:General programming packages]: function libraries  e.g. OpenGL, DirectX, Vulkan, WebGL', size=32, color='black'))
beat(p, '''Pictures pass through several coordinate systems. Each object is first made in its own modelling coordinates. Then all objects are placed together in world coordinates. Then they're converted to normalised device coordinates, from zero to one, which don't depend on any screen. Finally, device coordinates are the actual pixels of a particular screen.''',
     *Flow(200, 400, ['Modelling coords', 'World coords', 'Normalised device (0 to 1)', 'Device coords (pixels)'], w=330, h=90, gap=70, size=26, fill='sky'),
     T(0, 'each object', x=230, y=540, size=26, color='grey'), T(0, 'whole scene', x=630, y=540, size=26, color='grey'),
     T(0, 'any screen', x=1030, y=540, size=26, color='grey'), T(0, 'this screen', x=1430, y=540, size=26, color='grey'))
beat(p, '''Graphics functions are grouped as: output primitives like lines and circles, attributes like colour, geometric transformations, viewing transformations, input functions, and control operations.''',
     T(11, 'Functions: output primitives · attributes · transformations · viewing · input · control', size=32, color='green'))

p = page('Graphics Standards', 6)
beat(p, '''Why standards? So that a graphics program can move from one computer to another without rewriting. That's called portability.
The first standard was G K S, the Graphical Kernel System, from 1984, for 2D graphics, later extended to 3D. Then PHIGS, the Programmer's Hierarchical Interactive Graphics Standard, added 3D and hierarchical objects. PHIGS plus added shading and lighting.''',
     T(0, 'Standards give [h:portability]: the same program runs on different computers', size=34, color='black'),
     Tab(180, L(1) + 10, [330, 650, 600], 56, [['Standard', 'Full form', 'Note'], ['GKS', 'Graphical Kernel System', 'first standard (1984), 2D, then 3D'],
                                             ['PHIGS', "Programmer's Hierarchical Interactive Graphics Standard", '3D, hierarchical objects'],
                                             ['PHIGS+', 'PHIGS plus', 'adds shading and lighting'], ['OpenGL', 'Open Graphics Library', 'industry standard API, 2D + 3D'],
                                             ['CGI / CGM', 'Computer Graphics Interface / Metafile', 'device interface / file format']], color='blue', size=26))
beat(p, '''OpenGL, the Open Graphics Library, became the most popular standard interface, available on almost every system. C G I, the Computer Graphics Interface, is a standard for talking to devices, and C G M, the Computer Graphics Metafile, is a standard format for storing pictures in a file.''',
     Stamp(1550, L(10), '5 MARKS', rot=-6))
