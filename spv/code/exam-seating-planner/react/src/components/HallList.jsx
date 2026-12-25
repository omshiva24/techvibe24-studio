import Field from './Field.jsx';
import { emptyHall, seatsIn } from '../data.js';

// Step 3: halls (rows from front to back, benches across, seats on each bench).
export default function HallList({ halls, onChange }) {
  const edit = (i, key, value) =>
    onChange(halls.map((h, j) => (j === i ? { ...h, [key]: value } : h)));
  const remove = i => {
    const next = halls.filter((_, j) => j !== i);
    onChange(next.length ? next : [emptyHall()]);
  };

  return (
    <section className="step">
      <h2>
        <span className="n">3</span> Halls
      </h2>
      <p className="hint">Rows go from the front to the back. A bench usually seats 2 students.</p>
      {halls.map((h, i) => {
        const seats = seatsIn(h);
        return (
          <div className="row hall" key={h.id || i}>
            <Field
              label="Hall name"
              wide
              value={h.name}
              placeholder="Hall A"
              onChange={v => edit(i, 'name', v)}
            />
            <Field
              label="Rows"
              type="number"
              min="1"
              max="30"
              value={h.rows}
              placeholder="8"
              onChange={v => edit(i, 'rows', v)}
            />
            <Field
              label="Benches"
              type="number"
              min="1"
              max="12"
              value={h.benches}
              placeholder="4"
              onChange={v => edit(i, 'benches', v)}
            />
            <Field
              label="Per bench"
              type="number"
              min="1"
              max="3"
              value={h.perBench}
              placeholder="2"
              onChange={v => edit(i, 'perBench', v)}
            />
            <span className="count">
              {seats ? (
                <>
                  <b>{seats}</b> seats
                </>
              ) : (
                'Type rows, benches and seats per bench'
              )}
            </span>
            <button
              className="remove"
              type="button"
              aria-label="Remove hall"
              onClick={() => remove(i)}
            >
              ×
            </button>
          </div>
        );
      })}
      <button className="add" type="button" onClick={() => onChange([...halls, emptyHall()])}>
        + Add hall
      </button>
    </section>
  );
}
