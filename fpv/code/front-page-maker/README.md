# Front Page Maker

Make a neat **assignment, lab record, project or seminar report front page in one minute**, then print it or save it as a PDF.

**Live app:** https://front-page-maker-omshiva.vercel.app

![Front Page Maker](screenshot.png)

## Why I made this

Every semester, students lose hours making front pages: fixing borders, centring text and redoing it for every subject. I made Front Page Maker so that any student can make a clean, correctly formatted front page in one minute, for free, on any phone or laptop, without installing anything.

## Features

- **Live preview:** the A4 page updates as you type
- **4 document types:** Assignment, Lab Record, Project Report, Seminar Report
- **3 page styles:** Classic (double border), Modern (colour band), Minimal
- **College logo** upload (optional)
- **Print / Save as PDF:** exactly one A4 page, grey hints are never printed
- **Remembers your details** in your own browser (localStorage). Nothing is uploaded
- **Works on phones:** the page shrinks to fit the screen

## How it works

| File | Job |
| --- | --- |
| `index.html` | The form (left) and the A4 page (right). Every page field has a `data-bind` name that matches a form field. |
| `style.css` | The two-column layout, an A4 page sized in millimetres (210 × 297 mm), the three styles, the phone layout and the print rules (`@page`, `@media print`). |
| `script.js` | Reads the form with `FormData`, copies each value into its `data-bind` element, saves to `localStorage`, reads the logo with `FileReader`, scales the page on small screens and prints. |

No frameworks, no build step: just HTML, CSS and JavaScript. Open `index.html` in a browser to run it.

## Video tutorial

The full step-by-step build is on my YouTube channel, [TechVibe24](https://youtube.com/@techvibe24).

## Author

**P Om Shiva**, M.Tech CSE (2nd year), Pondicherry University

## Licence

© 2026 P Om Shiva. **All rights reserved.** You may view the code and use the published app. Copying, modifying or publishing this project, in whole or in part, needs my written permission. See [LICENSE](LICENSE).
