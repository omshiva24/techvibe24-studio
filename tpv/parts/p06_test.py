# ===================================================================================== STEP 6: TEST LIKE A USER
chapter(6, 'Step six. Test like a user.')

p = page('Try to Break Your Own App', 6)
beat(p, '''An app that only works when you use it carefully, is not finished. Real users tap the wrong button, type strange numbers, and use tiny phones. So test it like a user, and then try hard to break it. Here's my list for this app.''',
     S(0, 'Try to break it:', color='black'),
     *Bul(1, 'Zero classes held: no divide-by-zero, no "NaN%"'),
     *Bul(2, 'Attended more than held: show a clear error'),
     *Bul(3, 'Target 100%: one absence and it can never be reached'),
     *Bul(4, 'Reload the page: are my subjects still there?'),
     *Bul(5, 'A small phone: do the buttons still fit?'),
     Stamp(1500, 110, 'BREAK IT', rot=-6))
beat(p, '''Here's one problem this list caught. If someone types nine classes attended out of five held, the app must not show a crazy percentage. It must say clearly what's wrong, and the message disappears as soon as they fix it.''',
     ImgW(180, L(7) - 20, 860, 'form_error.png'),
     T(8, '9 attended out of 5 held?', x=1110, size=32, font='bold', color='black'),
     T(9, 'A clear error, not a crazy %.', x=1110, size=32, color='red'),
     T(10, 'It disappears when you fix it.', x=1110, size=32, color='green'))

p = page('Test the Maths Automatically', 6)
beat(p, '''For the maths, I didn't test by hand. I wrote a tiny test that tries every case: every number of classes up to seventy-nine, every possible attended count, and eight different targets. For each answer, it checks that the number is exact: missing one more class, or attending one fewer, really breaks the rule.''',
     *Card(L(0) + 6, ['for target in 60, 65, 70, 75, 80, 85, 90, 95:', '  for T (held) in 1 ... 79:', '    for A (attended) in 0 ... T:',
                      '      answer = plan(A, T, target)', '      check: the answer is enough', '      check: one less is NOT enough'],
           'the test (pseudocode)', w=1100, size=28, gap=46, fill='sky'))
beat(p, '''The result: zero mistakes, across more than twenty-five thousand cases. Now I trust the numbers. And whenever I change the code, I run this test again, and it takes one second.''',
     *Out(L(7) + 10, ['cases checked: 25,912', 'formula mismatches: 0', 'JS errors: []'], 'output', w=700, size=28, gap=46),
     T(8, '25,912 cases, 0 mistakes.', x=1000, size=38, font='bold', color='green'),
     T(9, 'Change the code? Run it again: 1 second.', x=1000, size=32, color='blue'),
     Stamp(1500, 110, '0 BUGS', color='green', rot=-6))
