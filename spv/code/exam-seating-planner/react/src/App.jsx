/*
  Exam Seating Planner (React version).
  The seating maths is the same seating.js file as the HTML version.
  © 2026 P Om Shiva. All rights reserved.
*/
import { useEffect, useState } from 'react';
import { makeRolls, planSeating } from './seating.js';
import { KEY, blank, sample, seatsIn } from './data.js';
import ExamForm from './components/ExamForm.jsx';
import BranchList from './components/BranchList.jsx';
import HallList from './components/HallList.jsx';
import Results from './components/Results.jsx';
import EmptyState from './components/EmptyState.jsx';
import About from './components/About.jsx';

function loadSaved() {
  try {
    return JSON.parse(localStorage.getItem(KEY)) || blank();
  } catch {
    return blank();
  }
}
const hasData = s => s.branches.some(b => makeRolls(b).length) && s.halls.some(h => seatsIn(h) > 0);

export default function App() {
  const [state, setState] = useState(loadSaved);
  const [plan, setPlan] = useState(() =>
    hasData(state) ? planSeating(state.branches, state.halls, state.strict) : null
  );
  const [msg, setMsg] = useState('');

  // Save every change in this browser.
  useEffect(() => {
    try {
      localStorage.setItem(KEY, JSON.stringify(state));
    } catch {
      /* private mode: keep working */
    }
  }, [state]);

  const update = patch => setState(s => ({ ...s, ...patch }));

  function runPlan(s = state) {
    const students = s.branches.reduce((n, b) => n + makeRolls(b).length, 0);
    const seats = s.halls.reduce((n, h) => n + seatsIn(h), 0);
    if (!students)
      return setMsg('Add at least one branch with a prefix and a range of roll numbers.');
    if (!seats) return setMsg('Add at least one hall with rows, benches and seats per bench.');
    setMsg('');
    setPlan(planSeating(s.branches, s.halls, s.strict));
    if (window.innerWidth < 900)
      document.getElementById('output').scrollIntoView({ behavior: 'smooth' });
  }

  function toggleStrict(checked) {
    const next = { ...state, strict: checked };
    setState(next);
    if (plan) runPlan(next);
  }

  function loadSample() {
    const s = sample();
    setState(s);
    runPlan(s);
  }

  function clearAll() {
    if (!confirm('Clear all branches and halls?')) return;
    setState(blank());
    setPlan(null);
    setMsg('');
  }

  return (
    <>
      <header className="top">
        <div className="brand">
          <svg className="mark" viewBox="0 0 32 32" aria-hidden="true">
            <rect width="32" height="32" rx="7" fill="#14213d" />
            <rect x="6" y="7" width="8" height="7" rx="2" fill="#ffb703" />
            <rect x="18" y="7" width="8" height="7" rx="2" fill="#8ecae6" />
            <rect x="6" y="18" width="8" height="7" rx="2" fill="#8ecae6" />
            <rect x="18" y="18" width="8" height="7" rx="2" fill="#ffb703" />
          </svg>
          <div>
            <h1>Exam Seating Planner</h1>
            <p>Seat every student so that no two from the same branch sit side by side.</p>
          </div>
        </div>
        <a className="about-link" href="#about">
          Why I made this
        </a>
      </header>

      <main className="layout">
        <aside className="inputs">
          <ExamForm exam={state.exam} onChange={exam => update({ exam })} />
          <BranchList branches={state.branches} onChange={branches => update({ branches })} />
          <HallList halls={state.halls} onChange={halls => update({ halls })} />
          <section className="step go">
            <label className="rule">
              <input
                type="checkbox"
                checked={state.strict}
                onChange={e => toggleStrict(e.target.checked)}
              />
              <span>
                <b>Strict rule:</b> leave a seat empty rather than put two students of the same
                branch next to each other
              </span>
            </label>
            <button className="primary" type="button" onClick={() => runPlan()}>
              Plan seating
            </button>
            <p className="msg" role="alert">
              {msg}
            </p>
            <div className="small-actions">
              <button type="button" onClick={loadSample}>
                Load sample
              </button>
              <button type="button" onClick={clearAll}>
                Clear all
              </button>
            </div>
          </section>
        </aside>

        <section className="output" id="output">
          {plan ? <Results plan={plan} exam={state.exam} strict={state.strict} /> : <EmptyState />}
        </section>
      </main>

      <About />
    </>
  );
}
