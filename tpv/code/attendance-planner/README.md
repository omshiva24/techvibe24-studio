# Attendance Planner

Know **exactly how many classes you can miss, or must attend, to stay above 75%** in every subject.

**Live app:** https://attendance-planner-omshiva.vercel.app

![Attendance Planner](screenshot.png)

## Why I made this

Most colleges in India need 75% attendance to sit for the exam. Students keep guessing: "Can I miss tomorrow's class?" A wrong guess can cost a whole semester. I made Attendance Planner so that every student knows the exact answer for every subject in one tap, for free, on any phone, without installing anything.

## Features

- **One tap after every class:** Present or Absent, with Undo
- **Clear answer for every subject:** "You can miss the next 4 classes" or "Attend the next 6 classes in a row"
- **Colour status:** green = safe, amber = right on the line, red = below the target
- **Any target:** 75% by default, change it to your college's rule
- **Overall attendance** across all subjects
- **Saved in your own browser** (localStorage). Nothing is uploaded
- **Works on phones**, no install

## The maths

`A` = classes attended, `T` = classes held, `t` = target (0.75 for 75%).

| Situation | Formula |
| --- | --- |
| Above the target: how many classes can I miss? | `x = floor(A / t − T)` |
| Below the target: how many classes must I attend in a row? | `y = ceil((t × T − A) / (1 − t))` |

## How it works

| File | Job |
| --- | --- |
| `index.html` | The header with the target %, the overall box, the subject list, the Add form and a `<template>` for one subject card. |
| `style.css` | Colours, the card grid, the progress bar with a line at the target %, and the phone layout. |
| `script.js` | `plan()` does the maths, `render()` draws every card, Present/Absent/Undo update a subject, the Add form checks its input, and `save()`/`load()` keep everything in `localStorage`. |

No frameworks, no build step: just HTML, CSS and JavaScript. Open `index.html` in a browser to run it.

## Video

How this project was planned, built, tested and put online is in my YouTube video on [TechVibe24](https://youtube.com/@techvibe24).

## Author

**P Om Shiva**, M.Tech CSE (2nd year), Pondicherry University

## Licence

© 2026 P Om Shiva. All rights reserved. See [LICENSE](LICENSE). Please ask before copying or reusing this project.
