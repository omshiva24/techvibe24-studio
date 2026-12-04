# ===================================================================================== INTRO
p = page('Human Computer Interaction', 0, kind='cover')
beat(p, '''Human Computer Interaction. The complete syllabus, all seven units, in one video. Every topic is explained in simple words, with real examples,
and every model and numerical is solved step by step, so that no doubt is left.''')
beat(p, '''This video follows the common university syllabus for B Tech, M Tech, M C A and B Sc computer science. Every number was checked with a computer program.
The handwritten notes from this video are in a free P D F, and the link is in the description. Let's start.''')

p = page('The Syllabus Map', 0)
beat(p, '''Here's the whole syllabus on one page. Unit one: the objective, scope and outcome of the course. Unit two: the history of H C I, interactive system design, usability, H C I and software engineering, G U I design and aesthetics, and prototyping.''',
     Tab(180, 236, [130, 1420], 58, [
         ['Unit', 'Topics (chapter numbers)'],
         ['1', 'What HCI is · objective, scope and outcome of the course (1-2)'],
         ['2', 'History · interactive system design · usability · HCI & SE · GUI design & aesthetics · prototyping (3-8)'],
         ['3', 'Model-based design · GOMS · KLM · CMN-GOMS · Fitts\' law · Hick-Hyman law · case studies (9-15)'],
         ['4', 'Shneiderman · Norman\'s principles + model · Nielsen\'s heuristics · heuristic evaluation · CI · CW (16-22)'],
         ['5', 'Empirical research · research questions · experiment design · data analysis · one-way ANOVA (23-27)'],
         ['6', 'HTA · CTT · dialog design with FSM, state charts and Petri nets (28-32)'],
         ['7', 'Cognitive architectures · Model Human Processor · OOP · object-oriented UI modelling (33-36)']],
         color='blue', size=24, fills={(1, 0): 'sky'}))
beat(p, '''Unit three: model-based design: GOMS, the keystroke-level model, Fitts' law and Hick-Hyman's law. Unit four: the famous guidelines of Shneiderman, Norman and Nielsen, and three evaluation methods.
Unit five: experiments and one-way ANOVA. Unit six: task models and dialog design. And unit seven: cognitive architectures, the Model Human Processor, and object-oriented modelling of user interfaces.''',
     HL(184, 236 + 58 * 3 + 6, 122, 46, 'green'), HL(184, 236 + 58 * 4 + 6, 122, 46, 'pink'), HL(184, 236 + 58 * 5 + 6, 122, 46, 'yellow'),
     HL(184, 236 + 58 * 6 + 6, 122, 46, 'grey'), HL(184, 236 + 58 * 7 + 6, 122, 46, 'sky'))
beat(p, '''Chapter thirty-seven is a full revision, with every formula and list on one page, and the most asked exam questions.
Use the chapters in the description to jump to any topic, and pause the video to try each numerical yourself before you see the answer.''',
     T(13, 'Ch 37 = revision: every formula + most asked questions', size=34, color='black'),
     T(14, 'Tip: [h:pause and solve] each numerical first, then check', size=34, color='green'),
     Stamp(1500, L(14) - 30, 'ALL 7 UNITS', rot=-6))
