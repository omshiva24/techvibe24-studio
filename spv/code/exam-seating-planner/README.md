# Exam Seating Planner

Seat every student so that **no two students of the same branch sit side by side or one behind the other**, then print the hall charts, the door notices and a seat list for everyone.

**Live app (HTML, CSS, JavaScript):** https://exam-seating-planner-omshiva.vercel.app
**Live app (React):** https://exam-seating-planner-react-omshiva.vercel.app
**Made by:** P Om Shiva, M.Tech CSE (2nd year), Pondicherry University
**Built step by step on:** [TechVibe24 on YouTube](https://youtube.com/@techvibe24)

> © 2026 P Om Shiva. All rights reserved. This code is public to read, not to copy. See [LICENSE](LICENSE).

![Exam Seating Planner](screenshot.png)

## Why I made this

Before every exam, someone in the department spends hours on a spreadsheet, moving roll numbers around so that friends from the same class do not sit together. One small mistake and the whole chart is printed again. I made Exam Seating Planner so that this job takes one minute: type the branches and the halls, press one button, and print everything. It is free, it runs in your browser, and nothing you type leaves your computer.

## Features

- **Branches from a roll-number range:** prefix `23CS` + `001` to `060` gives 23CS001 … 23CS060, with absent or detained roll numbers skipped
- **Halls of any shape:** rows from front to back, benches across, 1 to 3 seats on a bench
- **The rule:** a student never has someone from the same branch on the left or right, or directly in front or behind
- **Strict or relaxed:** strict leaves a seat empty when the rule cannot be kept; relaxed fills every seat and counts each break in red
- **Hall charts** with the board at the front, a colour for each branch, and one hall per page when printed (A4 landscape)
- **Door notices:** which roll numbers sit in which hall, ready to stick on the door
- **Find my seat:** type a roll number to get the hall, row, bench and seat, highlighted on the chart
- **Download CSV** for Excel or Google Sheets
- **Saved in your browser** (localStorage) and works on phones

## How the seating works

Seats are filled one by one, row by row from the front. For each seat the planner looks at the student on the left and the student in front, and picks **the branch with the most students still waiting that is not the same as either of them**. Taking the biggest branch first keeps it from piling up at the end, the same greedy idea as the "reorganise string" interview problem. Inside each branch, students are seated in roll-number order, so every door notice is a neat range. When only one branch is left and the rule cannot be kept, strict mode leaves that seat empty.

All of this lives in one plain JavaScript file, `seating.js`, with no page code in it. The React version uses the very same file.

## How it is built

| HTML version (root folder) | Job |
| --- | --- |
| `index.html` | The three input steps, the results area and two `<template>`s for a branch row and a hall row |
| `style.css` | Layout, the hall chart grid, the phone layout and the print layout |
| `seating.js` | `makeRolls()`, `planSeating()`, `findSeat()`, `doorNotice()` and `toCSV()`: all the maths |
| `app.js` | Reads the inputs, saves them in `localStorage`, runs the plan and draws the stats, door notices and hall charts |

| React version (`react/`) | Job |
| --- | --- |
| `src/App.jsx` | The page: state, saving, the Plan button and the strict rule |
| `src/components/` | `ExamForm`, `BranchList`, `HallList`, `Results`, `HallChart`, `EmptyState`, `About` |
| `src/seating.js` | The same `seating.js` with one `export` line added |
| `src/data.js` | Colours, sample data and small helpers |

**Run the HTML version:** open `index.html` in a browser. No install, no build step.
**Run the tests:** `node tests/seating.test.js` (8,000 random exams: every student seated once, and strict mode never seats one branch together).
**Run the React version:** `cd react`, then `npm install` and `npm run dev`.

## Licence

© 2026 P Om Shiva. All rights reserved. You may read the code and use the published app. Copying, changing or publishing this code needs the author's written permission. Fonts, React and Vite keep their own licences: see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
