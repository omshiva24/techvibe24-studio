import { seatName } from '../seating.js';
import { COLORS } from '../data.js';

// One hall: legend, the board at the front, then every row of benches.
export default function HallChart({ hall, branches, examText, hit }) {
  const inHall = [
    ...new Set(
      hall.grid
        .flat()
        .filter(c => c && c.roll)
        .map(c => c.b)
    )
  ].sort((a, b) => a - b);

  return (
    <article className="hall-card">
      <div className="hall-head">
        <h3>{hall.name || 'Hall'}</h3>
        <span>
          {hall.used} of {hall.rows * hall.benches * hall.perBench} seats used
        </span>
      </div>
      <div className="hall-exam">{examText}</div>
      <div className="legend">
        {inHall.map(b => (
          <span key={b} style={{ '--c': COLORS[b % COLORS.length] }}>
            <i />
            {branches[b].name}
          </span>
        ))}
      </div>
      <div className="board">FRONT · BOARD</div>
      <div className="scroll">
        <div
          className="grid"
          style={{ gridTemplateColumns: `auto repeat(${hall.benches}, minmax(min-content, 1fr))` }}
        >
          {hall.grid.map((row, r) => [
            <div className="rowno" key={'r' + r}>
              R{r + 1}
            </div>,
            ...Array.from({ length: hall.benches }, (_, bench) => (
              <div className="bench" key={r + '-' + bench}>
                {Array.from({ length: hall.perBench }, (_, k) => {
                  const c = row[bench * hall.perBench + k];
                  if (c && c.roll) {
                    const where = `Row ${r + 1}, bench ${bench + 1}, ${seatName(k, hall.perBench).toLowerCase()}`;
                    const cls =
                      'seat' +
                      (c.broke ? ' broke' : '') +
                      (hit === c.roll.toUpperCase() ? ' hit' : '');
                    return (
                      <div
                        key={k}
                        className={cls}
                        style={{ '--c': COLORS[c.b % COLORS.length] }}
                        data-roll={c.roll.toUpperCase()}
                        title={`${c.roll} · ${branches[c.b].name} · ${where}`}
                      >
                        {c.roll}
                      </div>
                    );
                  }
                  if (c && c.gap)
                    return (
                      <div
                        key={k}
                        className="seat gap"
                        title="Left empty so that the same branch does not sit together"
                      >
                        empty
                      </div>
                    );
                  return (
                    <div key={k} className="seat free">
                      ·
                    </div>
                  );
                })}
              </div>
            ))
          ])}
        </div>
      </div>
    </article>
  );
}
