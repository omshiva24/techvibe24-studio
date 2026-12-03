# ===================================================================================== INTRO
p = page('Computer Graphics & Multimedia', 0, kind='cover')
beat(p, '''Computer Graphics and Multimedia. The complete syllabus, all six units, in one video. Every topic is explained in simple words,
and every numerical is solved step by step, so that no doubt is left.''')
beat(p, '''This video follows the common university syllabus for B Tech, M C A, B C A and B Sc computer science. Every answer was checked with a computer program.
The handwritten notes from this video are in a free P D F, and the link is in the description. Let's start.''')

p = page('The Syllabus Map', 0)
beat(p, '''Here's the whole syllabus on one page. Unit one: the basics: applications, display devices, raster and random scan systems, input devices, and graphics software and standards.
Unit two: graphics primitives: lines, circles and ellipses, polygon filling, attributes, and aliasing.''',
     Tab(180, 236, [130, 1420], 60, [
         ['Unit', 'Topics (chapter numbers)'],
         ['1', 'Basics, applications, display devices, raster vs random scan, input devices, software & standards (1-6)'],
         ['2', 'DDA, Bresenham, midpoint circle & ellipse, polygon fill, boundary & flood fill, attributes, aliasing (7-14)'],
         ['3', '2D transformations, composite, reflection, shear, window to viewport, line & polygon clipping (15-21)'],
         ['4', '3D display, polygon surfaces, quadrics, splines, Bezier, B-spline, 3D transforms, projections (22-28)'],
         ['5', 'Illumination, halftoning & dithering, light & chromaticity, RGB, CMY, YIQ, HSV, HLS (29-32)'],
         ['6', 'Animation, key frames, morphing, tweening, tiling, fractals, turtle graphics, ray tracing (33-37)']],
         color='blue', size=24, fills={(1, 0): 'sky'}))
beat(p, '''Unit three: two-dimensional transformations, the viewing pipeline, and clipping. Unit four: three-dimensional graphics: surfaces, splines, Bezier and B-spline curves, 3D transformations and projections.
Unit five: illumination and colour models. And unit six: animation, and realism with fractals and ray tracing.''',
     HL(184, 236 + 60 * 3 + 6, 122, 48, 'green'), HL(184, 236 + 60 * 4 + 6, 122, 48, 'pink'),
     HL(184, 236 + 60 * 5 + 6, 122, 48, 'yellow'), HL(184, 236 + 60 * 6 + 6, 122, 48, 'grey'))
beat(p, '''Chapter thirty-eight is a full revision, with every formula in one place and the most asked exam questions.
Use the chapters in the description to jump to any topic, and pause the video to try each numerical yourself before you see the answer.''',
     T(12, 'Ch 38 = revision: every formula + most asked questions', size=34, color='black'),
     T(13, 'Tip: [h:pause and solve] each numerical first, then check', size=34, color='green'),
     Stamp(1500, L(13) - 30, 'ALL 6 UNITS', rot=-6))
