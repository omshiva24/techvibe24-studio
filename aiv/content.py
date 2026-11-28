'''"Study Smarter with AI: 7 hacks" video: narration beats + handwritten note elements.
Facts checked on 29 Nov 2026 (sources listed in the YouTube description).
Markup inside text: [r:red] [g:green] [k:black] [h:yellow highlight] [p:pink highlight]'''
import json

PAGES = []
def L(n): return 222 + 54 * n            # baseline of ruled line n (0..14)
def page(title, ch, kind='page', **kw): p = dict(kind=kind, title=title, ch=ch, beats=[], **kw); PAGES.append(p); return p
def beat(p, say, *els):
    flat = []
    for e in els:
        if isinstance(e, list): flat += e
        elif e: flat.append(e)
    p['beats'].append({'say': ' '.join(say.split()), 'els': flat})
def T(n, s, x=180, size=38, font='body', color='blue', y=None): return dict(t='text', x=int(round(x)), y=int(round(L(n) if y is None else y)), s=s, size=size, font=font, color=color)
def S(n, s, x=180, color='black', size=42, y=None): return T(n, s, x, size, 'bold', color, y)
def Box(x, y, w, h, label=None, color='black', size=32, fill=None, lc=None): return dict(t='rect', x=round(x), y=round(y), w=round(w), h=round(h), label=label, color=color, size=size, fill=fill, lc=lc or color)
def Arr(x1, y1, x2, y2, color='black', label=None, lx=0, ly=-14, curve=0, head=True, size=28, both=False, lc=None): return dict(t='arrow', p1=(round(x1), round(y1)), p2=(round(x2), round(y2)), color=color, label=label, lx=round(lx), ly=round(ly), curve=curve, head=head, size=size, both=both, lc=lc or color)
def Ln(pts, color='black', w=4): return dict(t='line', pts=[(round(a), round(b)) for a, b in pts], color=color, w=w)
def Tab(x, y, cw, rh, rows, color='black', size=30, hdr=True, order='row', colors=None, fills=None): return dict(t='table', x=x, y=y, cw=cw, rh=rh, rows=rows, color=color, size=size, hdr=hdr, order=order, colors={f'{r},{c}': v for (r, c), v in (colors or {}).items()}, fills={f'{r},{c}': v for (r, c), v in (fills or {}).items()})
def Stamp(x, y, text='IMP!', color='red', rot=-8, size=34): return dict(t='stamp', x=x, y=y, text=text, color=color, rot=rot, size=size)
def M(x, y, s, size=30, color='black'): return T(0, s, x=x, y=y, size=size, font='mono', color=color)
def Prompt(top, lines, label='PROMPT  (copy it from the free PDF)', x=180, w=1540, size=27, gap=44):
    '''sky-blue prompt card with monospace lines'''
    assert all(len(s) <= 88 for s in lines), [s for s in lines if len(s) > 88]
    h = 26 + gap * len(lines)
    return [T(0, label, x=x, y=top - 12, size=26, font='bold', color='red'), Box(x, top, w, h, None, 'blue', fill='sky'),
            *[M(x + 26, top + gap * (i + 1) - 4, s, size, 'black') for i, s in enumerate(lines)]]
def Flow(x, y, labels, w=300, h=70, gap=60, color='blue', size=30, fill=None):
    '''left-to-right boxes joined by arrows'''
    out = []
    for i, lab in enumerate(labels):
        bx = x + i * (w + gap); out.append(Box(bx, y, w, h, lab, color, size=size, fill=fill))
        if i: out.append(Arr(bx - gap + 6, y + h / 2, bx - 6, y + h / 2, 'black'))
    return out

def Bubble(x, y, w, lines, color='blue', fill='sky', size=30, gap=44):
    """chat bubble with handwritten lines"""
    h = 26 + gap * len(lines)
    return [Box(x, y, w, h, None, color, fill=fill), *[T(0, l, x=x + 24, y=y + gap * (i + 1) - 2, size=size, color=color) for i, l in enumerate(lines)]]

CHAPTERS = [
 (1, 'Your Own AI Tutor', ['Gemini Notebook (old name: NotebookLM)', 'Answers from YOUR notes', 'The tutor prompt'], 5),
 (2, 'Lectures into Notes', ['Record with permission', 'Whisper: free & offline', 'What the teacher stressed'], 5),
 (3, 'One Folder per Subject', ['The semester folder system', 'Find your syllabus gaps'], 4),
 (4, 'Crack the PYQ Pattern', ['Topic frequency table', '7-day plan', 'Verify every answer'], 5),
 (5, 'AI as Your Examiner', ['Write, snap, upload', 'Strict marking', 'Mistake-only revision'], 5),
 (6, 'Active Recall', ['The 40% vs 61% experiment', 'Flashcards & quizzes', 'Spaced revision'], 5),
 (7, 'Build & Show Your Work', ['Tools for your college', 'One-page portfolio'], 4),
 (8, '3 Golden Rules', ['Check facts', 'Learn, do not cheat', 'Permission & privacy'], 5),
 (9, 'Free Tool Kit & Offers', ['Free tools', 'Student offers (checked Nov 2026)'], 4),
]
def chapter(i):
    n, t, subs, stars = CHAPTERS[i - 1]
    return page(t, n, kind='chapter', num=n, subs=subs, stars=stars)

# =====================================================================================
p = page('Study Smarter with AI', 0, kind='cover')
beat(p, '''Most students use AI like a search engine. They ask a question, copy the answer, and forget it by tomorrow.
Smart students use AI in a completely different way.''')
beat(p, '''In this video: seven AI study hacks, the exact prompts to copy, the best free tools, and three golden rules so AI never gets you into trouble.
Every fact here is checked for November 2026.''')

p = page('Copy-Paste vs Smart Use', 0)
beat(p, '''Here's the difference. The average student asks AI a random question, copies the answer, and moves on.
The answer may even be wrong, and nothing goes into memory.''',
     S(0, 'Average student', color='red'),
     *Flow(200, 300, ['Random question'], w=560, color='red'), Arr(480, 376, 480, 424, 'red'),
     *Flow(200, 430, ['Copy the answer'], w=560, color='red'), Arr(480, 506, 480, 554, 'red'),
     *Flow(200, 560, ['Forget it by tomorrow'], w=560, color='red'),
     T(9, 'answer may be wrong, nothing checked', x=200, size=32, color='red'))
beat(p, '''The smart student first gives AI their own material: the syllabus, lecture notes, and previous year questions.
Then AI asks them questions, checks their answers, and finds their weak topics. That's the whole idea of this video:
give AI more context, and make it test you.''',
     S(0, 'Smart student', x=1000, color='green'),
     *Flow(1020, 300, ['Gives syllabus, notes, PYQs'], w=660, color='green'), Arr(1350, 376, 1350, 424, 'green'),
     *Flow(1020, 430, ['AI asks & checks answers'], w=660, color='green'), Arr(1350, 506, 1350, 554, 'green'),
     *Flow(1020, 560, ['Finds weak topics -> you remember'], w=660, color='green'),
     T(9, '[h:more context + make AI test you]', x=1020, size=34, color='black'))
beat(p, '''Here's the plan: seven hacks, three golden rules, and a free tool kit. All the prompts are also in a free P D F, and the link is in the description.''',
     T(11, '7 hacks  +  3 golden rules  +  free tool kit (offers checked 29 Nov 2026)', size=34, color='black'),
     T(12, 'All prompts in the free PDF -> link in description', size=34, color='blue'), Stamp(1600, L(12) - 30, 'FREE PDF', rot=-6))

# ===================================================================================== HACK 1
p = chapter(1)
beat(p, 'Hack one. Build your own AI tutor that knows your syllabus.')

p = page('Your AI Tutor: Gemini Notebook', 1)
beat(p, '''The best free tool for this is Google's Gemini Notebook. You may know it by its old name, Notebook L M. Google renamed it in July 2026.
Create one notebook for each subject, and add your sources: the syllabus, P D F notes, slides, a textbook chapter, a YouTube lecture link, or even an audio recording.''',
     T(0, '[h:Gemini Notebook] = old [k:NotebookLM]  (renamed 16 July 2026)', size=36),
     T(1, 'notebook.google.com  ·  one notebook per subject', size=32, color='black'), Stamp(1640, 150, 'NEW NAME', rot=-6),
     *[Box(200 + 290 * i, 360, 260, 66, s, 'blue', size=28) for i, s in enumerate(['Syllabus PDF', 'Notes / slides', 'Textbook chapter', 'YouTube lecture', 'Audio recording'])],
     *[Arr(330 + 290 * i, 430, 900, 500, 'grey') for i in range(5)],
     Box(700, 500, 400, 74, 'Your OS notebook', 'green', size=32, fill='green'))
beat(p, '''The free plan gives you one hundred notebooks, with up to fifty sources in each. And here's the big advantage: the answers come from your own sources, with citations.
You can click a citation and see the exact line in your notes. So you can check an answer, instead of trusting it blindly.''',
     T(7, 'Free plan: 100 notebooks, up to [h:50 sources] in each', size=34, color='black'),
     T(8, 'Answers come from YOUR sources, with [g:citations] -> click to see the exact line', size=34), Stamp(1680, L(7) - 30, 'FREE', rot=-8))
beat(p, '''Now paste this tutor prompt. The AI asks you one question at a time, from easy to hard, waits for your answer, and then tells you what you missed and where to revise.
The same prompt also works in Gemini, ChatGPT or Claude, especially in their study or learning modes.''',
     Prompt(L(10) - 10, ['You are my tutor for Operating Systems. Use ONLY my sources.',
                         'Ask me one question at a time, from easy to hard. Wait for my answer.',
                         'Then tell me what I got right, what I missed, and which source to revise.',
                         'After 10 questions, list my 3 weakest topics.']))

p = page('Demo: A Tutor Session', 1)
beat(p, '''Here's what a real session looks like. The AI starts with an easy question, and you answer in your own words, without looking at your notes.''',
     T(0, 'sample session (Operating Systems notebook)', size=28, color='grey'),
     Bubble(180, 270, 1000, ['AI:  Q1 (easy). What is a deadlock?']),
     Bubble(720, 370, 1000, ['You:  When two processes wait for each other forever.'], color='green', fill='green'))
beat(p, '''Then it tells you what was right, what you missed, and points to the exact source to revise. Here, the answer missed the four conditions for deadlock.''',
     Bubble(180, 470, 1240, ['AI:  Correct idea! But you missed the 4 conditions: mutual exclusion,',
                             'hold and wait, no preemption, circular wait.',
                             'Revise: Lecture 3 notes, page 2  [1]']))
beat(p, '''Then the next question gets a little harder. Easy to hard, with feedback after every answer. That's exactly how a good tutor teaches.''',
     Bubble(180, 650, 1000, ['AI:  Q2 (medium). Can a safe state lead to a deadlock?']),
     T(12, '[h:easy -> hard]  ·  feedback after every answer  ·  exact source to revise', size=34, color='black'))

# ===================================================================================== HACK 2
p = chapter(2)
beat(p, 'Hack two. Turn every lecture into clean notes.')

p = page('Lecture to Notes in 4 Steps', 2)
beat(p, '''Step one: ask your teacher if you can record the audio of the lecture. Many teachers say yes, but always ask first.
Step two: record on your phone, and name the file with the lecture number, the date and the topic.''',
     *Flow(180, 250, ['1. Ask permission', '2. Record audio', '3. Audio -> text', '4. Add board photo'], w=330, h=74, gap=74, size=30),
     T(4, 'file name:  L03_2026-11-20_Deadlocks.mp3', size=32, color='black'))
beat(p, '''Step three: turn the audio into text. The easy way: upload the audio file straight into your Gemini Notebook, and it converts the speech to text by itself.
The offline way: Whisper, a free and open source tool from Open A I that runs on your own laptop. Install it with one command, and transcribe with a second command.
If your laptop is slow, choose a smaller model.''',
     T(5, 'Easy: upload the MP3 into Gemini Notebook (it transcribes it)', size=32),
     T(6, '[h:Offline & free]: Whisper by OpenAI (open source, MIT licence)', size=32, color='black'),
     M(200, L(7) + 8, 'pip install -U openai-whisper        # also needs ffmpeg', 28, 'blue'),
     M(200, L(8) + 8, 'whisper L03.mp3 --model small --language en', 28, 'blue'),
     T(9, 'slow laptop -> small model;  good GPU -> turbo (more accurate)', size=30, color='green'))
beat(p, '''Step four: take a photo of the board and add it to the same notebook. Then use this prompt.
It lists everything the teacher repeated or called important, lecture by lecture. That's exactly what usually comes in your internal exams.''',
     Prompt(L(11) - 8, ['From lectures 1 to 5, list every point the teacher repeated or called',
                        '"important", with the lecture number. Then make a 1-page revision sheet.']))

# ===================================================================================== HACK 3
p = chapter(3)
beat(p, 'Hack three. One folder for every subject.')

TREE = ['OS_Semester3/', '|-- 01_Syllabus/', '|-- 02_Lectures/     (audio + board photos)', '|-- 03_Notes/', '|-- 04_PYQs/', '`-- 05_My_Answers/']
p = page('The Semester Folder System', 3)
beat(p, '''AI is only as good as the context you give it. So keep one folder for every subject, with five parts: the syllabus, lectures, notes,
previous year questions, and your own answer sheets.''',
     T(0, 'AI is only as good as the [h:context] you give it', size=36, color='black'),
     *[M(200, L(1) + 14 + 46 * i, s, 30, 'blue' if i else 'red') for i, s in enumerate(TREE)])
beat(p, '''Name every file clearly, like L zero three, the date, deadlocks. Clear names help you, and the AI, find things fast.
Then upload the folder into one notebook for that subject.''',
     T(0, 'clear names:', x=1100, y=L(2), size=32, color='green'), M(1100, L(3), 'L03_2026-11-20_Deadlocks.mp3', 26, 'green'),
     M(1100, L(4), 'PYQ_2024_OS.pdf', 26, 'green'), T(0, 'one folder -> one notebook', x=1100, y=L(5) + 6, size=32, color='black'))
beat(p, '''Now ask the most useful question of the semester: compare my syllabus with my lectures. Which syllabus topics were never covered in class,
and which were covered the most? In two minutes, you know your gaps before the exam, not after it.''',
     Prompt(L(9), ['Compare my syllabus with my lecture notes and transcripts.',
                   '1) Which syllabus topics were never covered in class?',
                   '2) Which topics were covered the most?   Answer as a table.']),
     Stamp(1640, L(8) - 20, 'GAP FINDER', rot=-6))

# ===================================================================================== HACK 4
p = chapter(4)
beat(p, 'Hack four. Crack the pattern of previous year questions.')

p = page('PYQ Pattern Finder', 4)
beat(p, '''Add the last five years of question papers to your notebook, and use this prompt. The AI makes a table of every topic,
how many years it was asked, and the total marks, sorted from highest to lowest.''',
     Prompt(L(0) + 10, ['These are question papers from the last 5 years.',
                        'Make a table: topic | years asked | total marks. Sort by total marks.',
                        'Then make a 7-day study plan that starts with the highest-mark topics.']))
beat(p, '''Here's a sample of what you get, for operating systems. Now you know where to spend your time first.
Ask for a seven day plan that starts with the highest mark topics.''',
     T(0, 'sample output (OS):', x=180, y=L(4) + 10, size=28, color='grey'),
     Tab(180, L(4) + 30, [560, 230, 230], 48, [['Topic', 'Years asked', 'Total marks'], ['Deadlocks (Banker\'s)', '5 / 5', '60'], ['CPU scheduling', '5 / 5', '55'],
         ['Paging & replacement', '4 / 5', '45'], ['Semaphores', '4 / 5', '40'], ['Disk scheduling', '3 / 5', '25']], size=28, fills={(1, 2): 'yellow', (2, 2): 'yellow'}),
     T(0, '-> study these first', x=1240, y=L(6) + 30, size=32, color='red'))
beat(p, '''To get solutions, ask the AI to solve step by step, show the formula at each step, and say clearly when it's not sure.
Then check every numerical answer with a calculator or your textbook. AI can make silly arithmetic mistakes, and you should catch them before the examiner does.''',
     Prompt(L(11) + 4, ['Solve Q3 step by step. Write the formula you use at each step.',
                        'If you are not sure about anything, say "NOT SURE" clearly.']),
     Stamp(1640, L(10) - 6, 'VERIFY!', rot=-8))

# ===================================================================================== HACK 5
p = chapter(5)
beat(p, 'Hack five. Make AI your strict examiner.')

p = page('AI as Your Examiner', 5)
beat(p, '''Solve a question paper on real paper, with a timer, just like the actual exam. Then take clear photos of your answers, and upload them.''',
     *Flow(180, 240, ['Write (timer on)', 'Snap photos', 'Upload', 'Get graded', 'Fix mistakes'], w=258, h=74, gap=63, size=28))
beat(p, '''Use this examiner prompt, and add the marking scheme if you have one. The AI marks every answer out of ten, shows where you lost marks,
and finds the mistakes you make again and again.''',
     Prompt(L(4), ['You are a strict university examiner. Marking scheme: [paste it here].',
                   'Grade each of my answers out of 10. Show exactly where I lost marks.',
                   'Then list the mistakes I repeat, and make a revision sheet for them only.']))
beat(p, '''Then ask for a short revision sheet that covers only your mistakes. One warning: AI grading is not perfect.
Use it to find your weak spots, not as your final marks.''',
     T(8, 'Revise [h:only your mistakes] -> fastest way to gain marks', size=34, color='black'),
     T(9, 'AI grading is not perfect: use it to find weak spots, not as final marks', size=32, color='red'))

p = page('Demo: Examiner Feedback', 5)
beat(p, '''Here's a sample of the feedback you get. Banker's algorithm, six out of ten. The need matrix was fully correct.''',
     T(0, 'sample feedback', size=28, color='grey'),
     Box(180, 250, 1540, 340, None, 'black'),
     M(210, 300, "Q2. Explain Banker's algorithm (10 marks)", 28, 'black'), T(0, 'Score: 6 / 10', x=1400, y=300, size=36, font='bold', color='red'),
     M(210, 360, 'Need matrix .......... 3/3', 28, 'black'), T(0, 'correct', x=760, y=360, size=30, color='green'))
beat(p, '''But the safe sequence had an error, and the final conclusion, that the system is in a safe state, was missing. That's four marks lost.''',
     M(210, 420, 'Safe sequence ........ 2/4', 28, 'black'), T(0, 'P3 cannot run before P1 (its Need > Work)', x=760, y=420, size=30, color='red'),
     M(210, 480, 'Final conclusion ..... 0/2', 28, 'black'), T(0, "'the system is in a safe state' is missing", x=760, y=480, size=30, color='red'),
     M(210, 540, 'Algorithm steps ...... 1/1', 28, 'black'))
beat(p, '''And look at the last line. The same mistake appears in three different answers. Fix that one habit, and you gain marks across the whole paper.''',
     T(9, 'Repeated mistake: [p:no final conclusion] in Q2, Q5 and Q7', size=36, color='black'),
     T(10, 'fix one habit -> gain marks across the whole paper', size=34, color='green'), Stamp(1620, L(9) - 20, 'PATTERN', rot=-6))

# ===================================================================================== HACK 6
p = chapter(6)
beat(p, 'Hack six. Active recall. And this one is backed by real research.')

p = page('The Science: Test Yourself', 6)
beat(p, '''In 2006, psychologists Roediger and Karpicke ran a famous experiment. One group of students read a passage four times.
Another group read it once, and then tested themselves three times.''',
     T(0, 'Roediger & Karpicke (2006), [k:Psychological Science]', size=34),
     T(1, 'Group A: read the passage 4 times', size=32, color='red'), T(2, 'Group B: read once + tested themselves 3 times', size=32, color='green'))
beat(p, '''Five minutes later, re reading looked better. But one week later, the re reading group remembered only forty percent, and the self testing group remembered sixty one percent.
And here's the twist: the re reading group felt more confident, even though they remembered less.''',
     T(3, '5 minutes later: A 83%, B 71%  (re-reading looks better at first)', size=30, color='grey'),
     Ln([(300, 920), (1000, 920)], 'black', 4),
     Box(380, 920 - 200, 200, 200, None, 'red', fill='pink'), Box(700, 920 - 305, 200, 305, None, 'green', fill='green'),
     T(0, '40%', x=440, y=920 - 214, size=40, font='bold', color='red'), T(0, '61%', x=760, y=920 - 319, size=40, font='bold', color='green'),
     T(0, 'A: re-read', x=400, y=962, size=30, color='red'), T(0, 'B: self-test', x=705, y=962, size=30, color='green'),
     T(0, 'recall after 1 week', x=1080, y=760, size=34, color='black'), T(0, 'Group A felt [p:more confident]', x=1080, y=820, size=32),
     T(0, '... but remembered less!', x=1080, y=876, size=32, color='red'))
beat(p, '''So reading your notes again feels good, but testing yourself actually works. And AI can make the tests for you.''',
     T(0, '[h:Testing yourself > reading again]', x=1080, y=640, size=36, color='black'))

p = page('Flashcards & Spaced Revision', 6)
beat(p, '''In Gemini Notebook, the studio panel can create flashcards and quizzes from your own sources. Or use this prompt in any AI to get clear flashcards.''',
     T(0, 'Gemini Notebook -> Studio -> [h:Flashcards] / [h:Quiz] (from your sources)', size=34, color='black'),
     Prompt(L(2), ['Make 20 flashcards from Lecture 4. One idea per card.',
                   'Mix definitions, "why" questions and one numerical.',
                   'Front: question. Back: answer in under 25 words.']))
beat(p, '''Then revise with gaps, for example after one day, three days and seven days. Each time, answer from memory first, and only then flip the card.
Free apps like Anki can schedule this for you.''',
     T(6, 'Revise with gaps:', size=34, color='black'),
     *Flow(180, L(6) + 30, ['Day 1', 'Day 3', 'Day 7', 'Before exam'], w=250, h=70, gap=80, size=32, color='green'),
     T(9, 'Answer from memory first, [k:then] flip the card', size=34),
     T(10, 'Anki (free on Android & computer) can schedule the gaps for you', size=32, color='green'))

# ===================================================================================== HACK 7
p = chapter(7)
beat(p, 'Hack seven. Build things, and show your work.')

p = page('Build Tools & a Portfolio', 7)
beat(p, '''You don't need to be an expert coder anymore. Use AI to build small useful tools for your college: a registration page for a club event,
a billing sheet for the canteen, or an attendance tracker. You learn real skills, you help people, and some will even pay you.''',
     T(0, 'Build small tools for your college with AI:', size=34, color='black'),
     *Flow(180, 300, ['Club event sign-up', 'Canteen billing sheet', 'Attendance tracker'], w=440, h=70, gap=70, size=30, color='blue'),
     T(4, 'learn real skills  ·  help people  ·  some will pay you', size=32, color='green'))
beat(p, '''On this channel, I built a full app called Notes to Quiz just by chatting with AI. Watch episode one of the AI project series to see how it's done.''',
     T(6, 'Example: [h:Notes2Quiz] app, built just by chatting with AI', size=34, color='black'),
     T(7, '-> watch AI Project Series EP 01 on @TECHVIBE24', size=32, color='red'))
beat(p, '''Then make a one page portfolio website with your name, your projects and a contact button. Host it free on GitHub Pages or Vercel.
When someone asks what you can do, just send them one link.''',
     Prompt(L(9) + 6, ['Build a one-page portfolio website for me in a single HTML file:',
                       'name, course, 3 projects with links, skills and a contact button.',
                       'Clean design, mobile friendly, no frameworks.']),
     T(13, 'Host free: GitHub Pages or Vercel', size=32, color='green'))

# ===================================================================================== GOLDEN RULES
p = chapter(8)
beat(p, 'Bonus. Three golden rules, so AI never gets you into trouble.')

p = page('3 Golden Rules', 8)
beat(p, '''Rule one: AI can be confidently wrong. Check important facts with your textbook or the cited source, and verify every numerical.''',
     Stamp(1640, 140, 'MUST FOLLOW', rot=-6),
     S(0, '1. AI can be confidently wrong', color='red'), T(1, 'check facts with your textbook / cited source;  verify every numerical', x=220, size=32))
beat(p, '''Rule two: use AI to learn, not to cheat. Follow your college's rules on AI, and never submit AI written work as your own.''',
     S(3, '2. Learn, don\'t cheat', color='red'), T(4, "follow your college's AI rules;  never submit AI-written work as your own", x=220, size=32))
beat(p, '''Rule three: permission and privacy. Ask before you record anyone, and never upload other people's personal details or confidential papers.''',
     S(6, '3. Permission & privacy', color='red'), T(7, "ask before recording;  no one else's personal data or confidential papers", x=220, size=32),
     T(10, '[h:AI = your tutor, not your answer sheet]', size=40, color='black'))

# ===================================================================================== TOOL KIT
p = chapter(9)
beat(p, 'Bonus. Your free AI tool kit, and the student offers that are live right now.')

p = page('Free Tool Kit', 9)
beat(p, '''Here's your free tool kit. Gemini Notebook for your AI tutor, flashcards and quizzes. Whisper for offline transcription.
The free plans of Gemini, ChatGPT or Claude for questions. Anki for spaced revision. And GitHub Pages or Vercel to host your website.''',
     Tab(180, 240, [520, 940], 54, [['Need', 'Free tool'], ['AI tutor, flashcards, quiz', 'Gemini Notebook (old name NotebookLM)'], ['Lecture audio -> text', 'Whisper (offline) or upload to Gemini Notebook'],
         ['Ask & learn', 'Free plans of Gemini, ChatGPT or Claude'], ['Spaced revision', 'Anki'], ['Portfolio website', 'GitHub Pages or Vercel']], size=29,
         colors={(r, 1): 'blue' for r in range(1, 6)}),
     Stamp(1600, 140, 'ALL FREE', color='green', rot=-6), T(10, 'Start with just one: [h:Gemini Notebook + the tutor prompt]', size=36, color='black'))

p = page('Student AI Offers (checked 29 Nov 2026)', 9)
beat(p, '''Now the offers, checked on the twenty ninth of November, 2026. Google AI Plus is free for one year for college students in India who are eighteen or older.
You must claim it by the thirty first of December, 2026. It needs a payment method, and after the free year it costs three hundred ninety nine rupees a month, unless you cancel.''',
     Stamp(1600, 140, 'CHECKED 29 NOV', rot=-6),
     T(0, '[g:LIVE]: Google AI Plus FREE for 12 months', size=38, font='bold', color='black'),
     T(1, 'college students in India, 18+  ·  claim by [h:31 Dec 2026]', size=32),
     T(2, 'needs a payment method;  Rs 399/month after the free year unless you cancel', size=32, color='red'))
beat(p, '''And be careful with old news. The free Google AI Pro year for Indian students ended in 2025. And Jio's eighteen month Google AI Pro offer closed to new users on the twenty ninth of October, 2026.
People who claimed it in time keep it for the full eighteen months, as long as they stay on an eligible plan.''',
     T(4, '[r:ENDED]: free Google AI Pro year for Indian students (2025 offer)', size=32, color='black'),
     T(5, '[r:CLOSED]: Jio 18-month Google AI Pro, new claims ended 29 Oct 2026', size=32, color='black'),
     T(6, 'already claimed? you keep it for 18 months on an eligible plan', size=30, color='green'),
     T(9, 'Offers change fast: always check the official page before you sign up', size=32, color='blue'))

p = page('Study smart!', 9, kind='outro')
beat(p, '''That's it. An AI tutor from your own notes, lectures into notes, one folder per subject, the question paper pattern, an AI examiner,
active recall, and your own portfolio. Comment which hack you'll try first. And for full subject one shot videos with handwritten notes,
check the playlists on this channel, and subscribe to TechVibe24.''')

if __name__ == '__main__':
    json.dump({'pages': PAGES, 'chapters': CHAPTERS}, open('ai_script.json', 'w'), indent=1, ensure_ascii=False)
    nb = sum(len(p['beats']) for p in PAGES); nw = sum(len(b['say'].split()) for p in PAGES for b in p['beats'])
    print('pages', len(PAGES), 'beats', nb, 'words', nw, 'est minutes', round(nw / 150, 1))
