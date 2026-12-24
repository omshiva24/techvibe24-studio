# ===================================================================================== STEP 3: PICK THE SIMPLEST TECH
chapter(3, 'Step three. Pick the simplest tech.')

p = page('Choose the Tech by the Job', 3)
TECH = [['Your project is a...', 'Simplest tech', 'Free hosting'],
        ['web tool / calculator', 'HTML, CSS, JavaScript', 'Vercel, Netlify, GitHub Pages'],
        ['data or ML demo', 'Python + Streamlit or Gradio', 'Streamlit Cloud, Hugging Face'],
        ['mobile app', 'Flutter', 'APK on GitHub, Play Store'],
        ['app with login / database', 'Firebase or Supabase', 'their free plan'],
        ['AI app', 'AI API + a small server function', 'Vercel (key in env variables)']]
TY = L(0) - 34
beat(p, '''Don't pick the tech first because it sounds cool. Pick the simplest tech that does the job. Here's a cheat sheet. A web tool or calculator: HTML, CSS and JavaScript, hosted free on Vercel, Netlify or GitHub Pages. A data or machine learning demo: Python with Streamlit or Gradio, hosted free on Streamlit Cloud or Hugging Face.''',
     Tab(180, TY, [470, 540, 560], 66, TECH, color='blue', size=28))
beat(p, '''A mobile app: Flutter. An app that needs login or a database: Firebase or Supabase, both have free plans. And an AI app: call an AI API from a small server function.''',
     HL(180, TY + 66 * 3, 1570, 66 * 2, 'yellow'))
beat(p, '''One warning for AI apps. Never put your API key inside your code. Keep it in an environment variable on the server. If the key reaches GitHub, anyone can copy it, and use it on your bill.''',
     HL(180, TY + 66 * 5, 1570, 66, 'pink'),
     T(8, 'AI apps: the API key lives in an environment variable, never in your code or on GitHub!', size=32, font='bold', color='red'))
beat(p, '''For our app, a web page is enough. No login, no server, no database. Each student's data stays in their own browser, using local storage. So: HTML, CSS and JavaScript, hosted free on Vercel. Simple, fast, and private.''',
     HL(180, TY + 66, 1570, 66, 'green'),
     T(10, 'Our pick: HTML + CSS + JavaScript, data in localStorage, free on Vercel.', size=34, font='bold', color='green'),
     T(11, 'No login · no server · no database · the data never leaves the phone', size=30, color='blue'),
     Stamp(1500, 110, 'KEEP IT SIMPLE', rot=-6, size=30))
