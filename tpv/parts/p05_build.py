# ===================================================================================== STEP 5: BUILD IN SMALL PIECES
chapter(5, 'Step five. Build in small pieces.')

p = page('One Small Piece at a Time', 5)
beat(p, '''Now build. But never all at once. Build one small piece, run it, see it work, and only then start the next piece. Here's the order I used for our app.''',
     *Steps(0, ['HTML skeleton: header, subject list, add form',
                'plan(): the maths from paper, tested in the browser console',
                'render(): draw one card for every subject',
                'Present, Absent and Undo buttons',
                'save() and load() with localStorage',
                'colours, the progress bar and the phone layout'], size=32, color='blue')[0])
beat(p, '''And after every piece that works, save a snapshot with git commit. If the next piece breaks everything, you can always go back to the last good version.''',
     *Code(L(7) + 10, ['git add .', 'git commit -m "plan(): attendance maths works"'], 'after every working piece', w=1100, size=26, gap=42),
     T(11, 'Small piece -> run it -> it works -> commit -> next piece', size=34, font='bold', color='green'),
     Stamp(1500, 110, 'COMMIT OFTEN', rot=-6, size=30))

p = page('The Heart of the App: plan()', 5)
PT, PG = L(0) - 4, 32
beat(p, '''Here's the heart of our app: the plan function. It's just the formulas from paper, written in JavaScript. It takes A, T and the target percent.''',
     *CF(PT, 'script.js', 19, 31, wrap=96, size=22, gap=PG),
     HLc(PT, PG, 0, 2, w=1540))
beat(p, '''If attended divided by held is at least the target, it calculates how many classes you can miss. If that number is zero, you're right on the line. Otherwise, you're safe.''',
     HLc(PT, PG, 6, 6, w=1540, color='green'))
beat(p, '''Otherwise, it calculates how many classes you must attend in a row. Every case returns a state: safe, edge, or danger, which picks the card's colour, and the sentence that the card shows.''',
     HLc(PT, PG, 15, 3, w=1540, color='pink'),
     T(13, 'state -> colour of the card   ·   text -> the sentence on the card', size=30, color='blue'),
     Stamp(1500, 110, 'THE BRAIN', rot=-6))

p = page('Use AI as a Teacher, Not a Copier', 5)
beat(p, '''Should you use AI tools like ChatGPT or Claude? Yes, but as a teacher, not a copier. Good uses: explain this error in simple words. Why does this line work? Give me edge cases to test. Review my code for bugs.''',
     Box(180, L(0) - 40, 760, 80, 'GOOD: AI as a teacher', 'green', size=34, fill='green'),
     *Bul(2, '"Explain this error in simple words"', color='green'), *Bul(3, '"Why does this line work?"', color='green'),
     *Bul(4, '"Give me edge cases to test"', color='green'), *Bul(5, '"Review my code for bugs"', color='green'))
beat(p, '''Bad uses: build my whole project. Pasting code that you don't understand. And pushing secret keys that it put in your code.''',
     Box(1000, L(0) - 40, 740, 80, 'BAD: AI as a copier', 'red', size=34, fill='pink'),
     *Bul(2, '"Build my whole project"', x=1020, color='red'), *Bul(3, 'pasting code you don\'t understand', x=1020, color='red'),
     *Bul(4, 'pushing secret keys to GitHub', x=1020, color='red'))
beat(p, '''The rule is simple: you must be able to explain every line you push. In an interview, they will ask you why. If you can't answer, the project hurts you, instead of helping you.''',
     T(8, 'Rule: you must be able to explain every line you push.', size=38, font='bold', color='black'),
     T(9, 'Interviewers will ask "why?" for any line.', size=32, color='red'),
     Stamp(1500, 110, 'EXPLAIN IT', rot=-6))
