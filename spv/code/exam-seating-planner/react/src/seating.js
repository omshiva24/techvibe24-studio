/*
  Exam Seating Planner: the seating logic.
  Plain JavaScript with no page code, so the same file works in the HTML version and the React version.
  © 2026 P Om Shiva. All rights reserved.
*/

// A seat in a plan is: { roll, b } for a student (b = branch number), { gap: true } for a seat left empty
// because of the rule, or null for a seat that is not needed.

// Turn one branch into its list of roll numbers.
// Example: prefix "23CS", from "001", to "060", skip "007, 23CS015" -> 23CS001 ... 23CS060 without 007 and 015.
function makeRolls(branch) {
  const prefix = (branch.prefix || '').trim();
  const fromText = String(branch.from || '').trim();
  const toText = String(branch.to || '').trim();
  const from = parseInt(fromText, 10);
  const to = parseInt(toText, 10);
  if (isNaN(from) || isNaN(to) || to < from) return [];

  const width = Math.max(fromText.length, toText.length); // keeps leading zeros: 001, 002 ...
  const skip = new Set(
    String(branch.skip || '')
      .split(/[\s,]+/)
      .filter(Boolean)
      .map(s => s.toUpperCase())
  );

  const rolls = [];
  for (let n = from; n <= to; n++) {
    const number = String(n).padStart(width, '0');
    const roll = prefix + number;
    if (skip.has(roll.toUpperCase()) || skip.has(number) || skip.has(String(n))) continue;
    rolls.push(roll);
  }
  return rolls;
}

// Plan the seating for every hall.
// branches: [{ name, prefix, from, to, skip }]
// halls:    [{ name, rows, benches, perBench }]   (perBench = seats on one bench, usually 2)
// strict:   true  -> leave a seat empty ({ gap: true }) rather than seat two students of one branch side by side
//           false -> fill every seat, and count each rule break
function planSeating(branches, halls, strict) {
  const queues = branches.map((b, i) => ({
    name: b.name.trim() || 'Branch ' + (i + 1),
    rolls: makeRolls(b),
    next: 0
  }));
  const left = q => q.rolls.length - q.next;
  const total = queues.reduce((sum, q) => sum + q.rolls.length, 0);
  let waiting = total;
  let ruleBreaks = 0;
  let emptySeats = 0;
  let capacity = 0;
  const planned = [];

  for (const hall of halls) {
    const rows = Math.max(0, parseInt(hall.rows, 10) || 0);
    const benches = Math.max(0, parseInt(hall.benches, 10) || 0);
    const perBench = Math.max(1, parseInt(hall.perBench, 10) || 1);
    const width = benches * perBench;
    capacity += rows * width;
    if (waiting === 0) {
      planned.push({ ...hall, rows, benches, perBench, grid: null, used: 0 });
      continue;
    }

    const grid = [];
    let used = 0;
    for (let r = 0; r < rows; r++) {
      grid.push([]);
      for (let s = 0; s < width; s++) {
        if (waiting === 0) {
          grid[r].push(null);
          continue;
        }
        const besideMe = s > 0 ? grid[r][s - 1] : null; // seat to the left
        const inFront = r > 0 ? grid[r - 1][s] : null; // seat in the row in front
        const clash = i => (besideMe && besideMe.b === i) || (inFront && inFront.b === i);

        // Greedy choice: the branch with the most students still waiting that does not clash.
        let pick = -1;
        for (let i = 0; i < queues.length; i++) {
          if (left(queues[i]) === 0 || clash(i)) continue;
          if (pick === -1 || left(queues[i]) > left(queues[pick])) pick = i;
        }
        let broke = false;
        if (pick === -1) {
          if (strict) {
            grid[r].push({ gap: true });
            emptySeats++;
            continue; // left empty on purpose
          }
          for (let i = 0; i < queues.length; i++) {
            if (left(queues[i]) > 0 && (pick === -1 || left(queues[i]) > left(queues[pick])))
              pick = i;
          }
          broke = true;
          ruleBreaks++;
        }
        const q = queues[pick];
        grid[r].push({ roll: q.rolls[q.next], b: pick, broke });
        q.next++;
        waiting--;
        used++;
      }
    }
    planned.push({ ...hall, rows, benches, perBench, grid, used });
  }

  return {
    branches: queues.map(q => ({ name: q.name, count: q.rolls.length })),
    halls: planned,
    total,
    seated: total - waiting,
    notSeated: waiting,
    capacity,
    emptySeats,
    ruleBreaks
  };
}

// Where is one roll number? Returns { hall, row, bench, seat } or null.
function findSeat(plan, roll) {
  const want = String(roll || '')
    .trim()
    .toUpperCase();
  if (!want) return null;
  for (const hall of plan.halls) {
    if (!hall.grid) continue;
    for (let r = 0; r < hall.grid.length; r++) {
      for (let s = 0; s < hall.grid[r].length; s++) {
        const cell = hall.grid[r][s];
        if (cell && cell.roll && cell.roll.toUpperCase() === want) {
          return {
            hall: hall.name,
            row: r + 1,
            bench: Math.floor(s / hall.perBench) + 1,
            seat: seatName(s % hall.perBench, hall.perBench),
            branch: plan.branches[cell.b].name
          };
        }
      }
    }
  }
  return null;
}

function seatName(i, perBench) {
  if (perBench === 2) return i === 0 ? 'Left' : 'Right';
  if (perBench === 3) return ['Left', 'Middle', 'Right'][i];
  return 'Seat ' + (i + 1);
}

// Door notice: for each hall, which roll numbers of each branch sit inside.
function doorNotice(plan) {
  return plan.halls
    .filter(h => h.grid && h.used > 0)
    .map(hall => {
      const lists = plan.branches.map(() => []);
      for (const row of hall.grid)
        for (const cell of row) if (cell && cell.roll) lists[cell.b].push(cell.roll);
      const parts = lists
        .map((rolls, b) =>
          rolls.length
            ? {
                branch: plan.branches[b].name,
                b,
                first: rolls[0],
                last: rolls[rolls.length - 1],
                count: rolls.length
              }
            : null
        )
        .filter(Boolean);
      return { hall: hall.name, used: hall.used, parts };
    });
}

// One line per student, ready for Excel.
function toCSV(plan) {
  const lines = ['Roll number,Branch,Hall,Row,Bench,Seat'];
  for (const hall of plan.halls) {
    if (!hall.grid) continue;
    hall.grid.forEach((row, r) =>
      row.forEach((cell, s) => {
        if (!cell || !cell.roll) return;
        const values = [
          cell.roll,
          plan.branches[cell.b].name,
          hall.name,
          r + 1,
          Math.floor(s / hall.perBench) + 1,
          seatName(s % hall.perBench, hall.perBench)
        ];
        lines.push(
          values
            .map(v => (/[",\n]/.test(String(v)) ? '"' + String(v).replace(/"/g, '""') + '"' : v))
            .join(',')
        );
      })
    );
  }
  return lines.join('\n');
}

// React version: the same logic file, with one extra line so components can import it.
export { makeRolls, planSeating, findSeat, doorNotice, toCSV, seatName };
