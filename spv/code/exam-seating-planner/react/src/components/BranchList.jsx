import Field from './Field.jsx';
import { makeRolls } from '../seating.js';
import { COLORS, emptyBranch } from '../data.js';

// Step 2: branches and their roll numbers.
export default function BranchList({ branches, onChange }) {
  const edit = (i, key, value) =>
    onChange(branches.map((b, j) => (j === i ? { ...b, [key]: value } : b)));
  const remove = i => {
    const next = branches.filter((_, j) => j !== i);
    onChange(next.length ? next : [emptyBranch()]);
  };

  return (
    <section className="step">
      <h2>
        <span className="n">2</span> Branches and roll numbers
      </h2>
      <p className="hint">
        Roll numbers are made from a prefix and a range: <b>23CS</b> + <b>001</b> to <b>060</b>{' '}
        gives 23CS001 … 23CS060.
      </p>
      {branches.map((b, i) => {
        const rolls = makeRolls(b);
        return (
          <div className="row branch" key={b.id || i} style={{ '--c': COLORS[i % COLORS.length] }}>
            <span className="dot" />
            <Field
              label="Branch"
              value={b.name}
              placeholder="CSE"
              onChange={v => edit(i, 'name', v)}
            />
            <Field
              label="Prefix"
              value={b.prefix}
              placeholder="23CS"
              onChange={v => edit(i, 'prefix', v)}
            />
            <Field
              label="From"
              value={b.from}
              placeholder="001"
              inputMode="numeric"
              onChange={v => edit(i, 'from', v)}
            />
            <Field
              label="To"
              value={b.to}
              placeholder="060"
              inputMode="numeric"
              onChange={v => edit(i, 'to', v)}
            />
            <Field
              label="Absent or skip (optional)"
              wide
              value={b.skip}
              placeholder="e.g. 007, 015"
              onChange={v => edit(i, 'skip', v)}
            />
            <span className="count">
              {rolls.length ? (
                <>
                  <b>{rolls.length}</b> students · {rolls[0]} … {rolls[rolls.length - 1]}
                </>
              ) : (
                'Type a prefix and a range of numbers'
              )}
            </span>
            <button
              className="remove"
              type="button"
              aria-label="Remove branch"
              onClick={() => remove(i)}
            >
              ×
            </button>
          </div>
        );
      })}
      <button className="add" type="button" onClick={() => onChange([...branches, emptyBranch()])}>
        + Add branch
      </button>
    </section>
  );
}
