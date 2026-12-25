import { useEffect, useState } from 'react';
import { doorNotice, findSeat, toCSV } from '../seating.js';
import { COLORS, examLine } from '../data.js';
import HallChart from './HallChart.jsx';

// Everything on the right: numbers, find my seat, door notices and hall charts.
export default function Results({ plan, exam, strict }) {
  const [roll, setRoll] = useState('');
  const [found, setFound] = useState(null); // { ok, text, roll }
  const examText = examLine(exam);
  useEffect(() => setFound(null), [plan]);

  useEffect(() => {
    if (!found || !found.ok) return;
    const el = document.querySelector(`.seat[data-roll="${CSS.escape(found.roll)}"]`);
    if (el) el.scrollIntoView({ behavior: 'smooth', block: 'center', inline: 'center' });
  }, [found]);

  const used = plan.halls.filter(h => h.used > 0);
  const stats = [
    [plan.total, 'Students'],
    [plan.seated, 'Seated'],
    [`${used.length} of ${plan.halls.length}`, 'Halls used'],
    [plan.capacity, 'Seats in all halls'],
    strict
      ? [plan.emptySeats, 'Seats left empty by the rule']
      : [plan.ruleBreaks, 'Same branch side by side', plan.ruleBreaks > 0]
  ];
  if (plan.notSeated) stats.push([plan.notSeated, 'Not seated: add more seats or halls', true]);

  function find(e) {
    e.preventDefault();
    const spot = findSeat(plan, roll);
    const want = roll.trim().toUpperCase();
    if (!spot) setFound(want ? { ok: false, text: `${roll.trim()} is not in this plan.` } : null);
    else
      setFound({
        ok: true,
        roll: want,
        text: `${want} (${spot.branch}): ${spot.hall} · Row ${spot.row} · Bench ${spot.bench} · ${spot.seat}`
      });
  }

  function downloadCSV() {
    const blob = new Blob(['\ufeff' + toCSV(plan)], { type: 'text/csv;charset=utf-8' });
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = 'seating-plan.csv';
    a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 1000);
  }

  return (
    <div>
      <div className="print-head">{examText}</div>
      <div className="stats">
        {stats.map(([value, label, warn]) => (
          <div key={label} className={warn ? 'stat warn' : 'stat'}>
            <b>{value}</b>
            <span>{label}</span>
          </div>
        ))}
      </div>
      <div className="toolbar">
        <form className="finder" onSubmit={find}>
          <label htmlFor="findRoll">Find my seat</label>
          <input
            id="findRoll"
            value={roll}
            onChange={e => setRoll(e.target.value)}
            placeholder="Type a roll number, e.g. 23CS014"
            autoComplete="off"
          />
          <button type="submit">Find</button>
        </form>
        <div className="toolbar-actions">
          <button type="button" onClick={() => window.print()}>
            Print hall charts
          </button>
          <button type="button" onClick={downloadCSV}>
            Download CSV
          </button>
        </div>
      </div>
      <p className={'found' + (found ? (found.ok ? ' ok' : ' no') : '')} aria-live="polite">
        {found ? found.text : ''}
      </p>

      <h2 className="section-title">Door notices</h2>
      <div className="notices">
        {doorNotice(plan).map(n => (
          <div className="notice" key={n.hall}>
            <h3>{n.hall}</h3>
            {n.parts.map(p => (
              <p key={p.branch} style={{ '--c': COLORS[p.b % COLORS.length] }}>
                <i />
                <span>
                  <b>{p.branch}</b>: {p.first} – {p.last} ({p.count})
                </span>
              </p>
            ))}
          </div>
        ))}
      </div>

      <h2 className="section-title">Hall charts</h2>
      {used.map((hall, i) => (
        <HallChart
          key={i}
          hall={hall}
          branches={plan.branches}
          examText={examText}
          hit={found && found.ok ? found.roll : ''}
        />
      ))}
    </div>
  );
}
