# ===================================================================================== INTRO
p = page('CUET PG 2027 Computer Science', 0, kind='cover')
beat(p, '''CUET PG 2027 Computer Science, in one video. This is the paper SCQP09, the one used for M C A and M Sc computer science admissions. I went through the real 2025 and 2026 papers, picked the ten topics that bring the most marks, and in this video I explain each one in simple words.''')
beat(p, '''Then we solve real previous year questions, step by step, and I'll show you the trap options the examiners use. The full study guide, with every question and solution, is linked in the description. Let's start.''')

p = page('The Exam at a Glance', 0)
beat(p, '''First, the exam pattern. There are seventy-five multiple choice questions, and you get ninety minutes. That's about seventy-two seconds per question. Each question carries four marks, so the paper is out of three hundred.''',
     Tab(180, 236, [520, 1000], 62, [
         ['Item', 'CUET PG Computer Science (SCQP09)'],
         ['Questions', '75 multiple-choice questions'],
         ['Time', '90 minutes  (about 72 seconds per question)'],
         ['Total marks', '300'],
         ['Marking', '+4 right,  -1 wrong,  0 if you skip'],
         ['Mode and language', 'computer-based test, English and Hindi']],
         color='blue', size=30, fills={(0, 0): 'sky', (0, 1): 'sky'}))
beat(p, '''A right answer gives plus four, a wrong answer gives minus one, and a skipped question gives zero. If the English and Hindi versions ever differ, the English version is final.''',
     HL(180, 236 + 62 * 4 + 6, 1520, 50, 'yellow'),
     T(8, '[r:Negative marking:] one wrong answer cancels a quarter of a right one.', size=32, color='black'))
beat(p, '''NTA's tentative calendar puts CUET PG 2027 in March 2027, so check the official website for the exact dates when the bulletin comes out. One more note: M.Tech computer science admissions use a different paper, MTQP04. This video is for SCQP09, but topics five to ten will help you there too.''',
     T(10, 'CUET PG 2027: expected in March 2027  (check exams.nta.nic.in/CUET-PG)', size=31, color='green'),
     T(11, 'M.Tech CSE uses a different paper: MTQP04. Topics 5-10 help for it too.', size=31, color='grey'),
     Stamp(1500, 120, 'SCQP09', rot=-6))

p = page('Where the 75 Questions Come From', 0)
beat(p, '''Now, where do the seventy-five questions come from? The syllabus has three units: thinking and decision making, which is reasoning; mathematics; and computer, which is operating systems, data structures and digital fundamentals. Here's how the 2025 paper split its questions.''',
     Tab(180, 236, [560, 330, 420], 62, [
         ['Unit', 'Questions in 2025', 'Topics in this video'],
         ['Mathematics', '20  (Q16-35)', '2, 3, 4'],
         ['Reasoning', '15  (Q1-15)', '1'],
         ['Operating systems', '14  (Q36-49)', '5, 6'],
         ['Data structures', '13  (Q50-62)', '7, 8'],
         ['Digital fundamentals', '13  (Q63-75)', '9, 10']],
         color='blue', size=30, fills={(0, c): 'sky' for c in range(3)}))
beat(p, '''Look at the first two rows. Maths and reasoning together gave thirty-five of the seventy-five questions. That's almost half the paper, and many computer science students ignore it. Don't. These are the fastest marks in the paper.''',
     HL(180, 236 + 62 + 6, 1310, 118, 'yellow'),
     T(8, 'Maths + reasoning = [r:35 of 75 questions] (almost half the paper)', size=34, font='bold', color='black'),
     T(9, 'Computer topics = 40 questions', size=32, color='blue'),
     Stamp(1500, 130, '35 / 75', rot=-6))
beat(p, '''The other forty questions are on operating systems, data structures and digital logic, almost equally split. So in this video, each unit gets the same care, and the topics are ordered as in the syllabus.''',
     T(11, 'Order in this video: reasoning, maths (3 topics), OS (2), DS (2), digital (2)', size=31, color='green'))

p = page('Negative Marking: When Should You Guess?', 0)
beat(p, '''Before the topics, one question every student asks: should I guess? Let's do the maths. Say p is the chance that your answer is right. Then one attempt gives you four p, minus one times one minus p. That simplifies to five p minus one.''',
     T(0, 'p = chance your answer is right', size=34, color='black'),
     T(2, 'Expected marks  =  4p  -  1(1 - p)  =  [r:5p - 1]', size=42, font='bold', color='blue'))
beat(p, '''A blind guess among four options means p is one quarter, so you expect plus a quarter mark. Small, but not a loss. If you can cut it down to two options, p is one half, and the guess is worth plus one point five marks on average. That's a lot.''',
     Tab(180, L(4) - 10, [700, 300, 420], 62, [
         ['Situation', 'p', 'Expected marks'],
         ['Blind guess (4 options left)', '1/4', '+0.25'],
         ['You removed 1 option (3 left)', '1/3', '+0.67'],
         ['You removed 2 options (2 left)', '1/2', '+1.5']],
         color='blue', size=30, colors={(3, 2): 'red'}, fills={(0, c): 'sky' for c in range(3)}))
beat(p, '''So the rule is simple. Skip a question only when you cannot rule out even one option. If you can remove even one wrong option, attempt it.''',
     Box(180, L(11) - 46, 1500, 76, None, 'green', fill='green'),
     T(11, 'Rule: skip only if you cannot rule out even ONE option.', x=210, size=36, font='bold', color='black'),
     Stamp(1500, 130, 'STRATEGY', rot=-6))

p = page('How Each Topic Works', 0)
beat(p, '''Each topic in this video has three parts. First, the idea in simple words. Second, the facts and formulas you must memorise. And third, real previous year questions with full solutions.''',
     *Flow(180, 260, ['1. The idea', '2. Formulas', '3. PYQs solved'], w=420, h=90, gap=90, color='blue', size=36, fill='sky'))
beat(p, '''A tag like 2025, Q 45 means question forty-five of the 2025 SCQP09 paper. A tag that says 2026 means a question from a 2026 Computer Science paper. Questions marked practice are not from past papers; they cover syllabus points that the past papers didn't show.''',
     T(5, '[r:2025 Q45]  = question 45 of the 2025 SCQP09 paper', size=34, color='black'),
     T(6, '[r:2026]  = a question from a CUET PG 2026 Computer Science paper', size=34, color='black'),
     T(7, '[g:Practice]  = not from a past paper; covers a syllabus point', size=34, color='black'),
     T(9, 'Pause before each solution and try it yourself first!', size=36, font='bold', color='red'))
