/*
  Exam Seating Planner: the page code (inputs, saving, drawing the plan).
  The seating maths lives in seating.js.
  © 2026 P Om Shiva. All rights reserved.
*/
const COLORS = [
  '#3a86ff',
  '#fb5607',
  '#2a9d8f',
  '#8338ec',
  '#ff006e',
  '#6a994e',
  '#d4a017',
  '#495057'
];
const KEY = 'exam-seating-planner-v1';
const $ = id => document.getElementById(id);

let state = load() || blank();
let plan = null;

// ---------- starting data ----------
function blank() {
  return {
    exam: { name: '', date: '', session: 'FN' },
    branches: [{ name: '', prefix: '', from: '', to: '', skip: '' }],
    halls: [{ name: '', rows: '', benches: '', perBench: '2' }],
    strict: true
  };
}
function sample() {
  return {
    exam: { name: 'End Semester Exam · Nov/Dec 2026', date: '2027-01-18', session: 'FN' },
    branches: [
      { name: 'CSE', prefix: '23CS', from: '001', to: '060', skip: '007, 015' },
      { name: 'ECE', prefix: '23EC', from: '001', to: '045', skip: '' },
      { name: 'MECH', prefix: '23ME', from: '001', to: '030', skip: '' }
    ],
    halls: [
      { name: 'Hall A (Room 101)', rows: '8', benches: '4', perBench: '2' },
      { name: 'Hall B (Room 102)', rows: '8', benches: '4', perBench: '2' },
      { name: 'Hall C (Room 201)', rows: '6', benches: '4', perBench: '2' }
    ],
    strict: true
  };
}

// ---------- saving in this browser ----------
function save() {
  try {
    localStorage.setItem(KEY, JSON.stringify(state));
  } catch (e) {
    /* private mode: keep working */
  }
}
function load() {
  try {
    return JSON.parse(localStorage.getItem(KEY));
  } catch (e) {
    return null;
  }
}

const esc = s =>
  String(s).replace(
    /[&<>"']/g,
    ch => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[ch]
  );

// ---------- inputs ----------
function renderInputs() {
  $('examName').value = state.exam.name;
  $('examDate').value = state.exam.date;
  $('examSession').value = state.exam.session;
  $('strict').checked = state.strict;

  const bl = $('branchList');
  bl.innerHTML = '';
  state.branches.forEach((b, i) => {
    const row = $('branchRow').content.firstElementChild.cloneNode(true);
    row.dataset.i = i;
    row.style.setProperty('--c', COLORS[i % COLORS.length]);
    row.querySelectorAll('input').forEach(inp => {
      inp.value = b[inp.dataset.k] || '';
    });
    bl.appendChild(row);
    showBranchCount(row, b);
  });

  const hl = $('hallList');
  hl.innerHTML = '';
  state.halls.forEach((h, i) => {
    const row = $('hallRow').content.firstElementChild.cloneNode(true);
    row.dataset.i = i;
    row.querySelectorAll('input').forEach(inp => {
      inp.value = h[inp.dataset.k] || '';
    });
    hl.appendChild(row);
    showHallCount(row, h);
  });
}
function showBranchCount(row, b) {
  const rolls = makeRolls(b);
  row.querySelector('.count').innerHTML = rolls.length
    ? `<b>${rolls.length}</b> students · ${esc(rolls[0])} … ${esc(rolls[rolls.length - 1])}`
    : 'Type a prefix and a range of numbers';
}
function showHallCount(row, h) {
  const seats =
    (parseInt(h.rows, 10) || 0) * (parseInt(h.benches, 10) || 0) * (parseInt(h.perBench, 10) || 0);
  row.querySelector('.count').innerHTML = seats
    ? `<b>${seats}</b> seats`
    : 'Type rows, benches and seats per bench';
}

$('branchList').addEventListener('input', e => {
  const row = e.target.closest('.row');
  if (!row) return;
  const b = state.branches[row.dataset.i];
  b[e.target.dataset.k] = e.target.value;
  showBranchCount(row, b);
  save();
});
$('hallList').addEventListener('input', e => {
  const row = e.target.closest('.row');
  if (!row) return;
  const h = state.halls[row.dataset.i];
  h[e.target.dataset.k] = e.target.value;
  showHallCount(row, h);
  save();
});
$('branchList').addEventListener('click', e => {
  if (!e.target.classList.contains('remove')) return;
  state.branches.splice(e.target.closest('.row').dataset.i, 1);
  if (!state.branches.length) state.branches.push(blank().branches[0]);
  save();
  renderInputs();
});
$('hallList').addEventListener('click', e => {
  if (!e.target.classList.contains('remove')) return;
  state.halls.splice(e.target.closest('.row').dataset.i, 1);
  if (!state.halls.length) state.halls.push(blank().halls[0]);
  save();
  renderInputs();
});
$('addBranch').addEventListener('click', () => {
  state.branches.push({ name: '', prefix: '', from: '', to: '', skip: '' });
  save();
  renderInputs();
});
$('addHall').addEventListener('click', () => {
  state.halls.push({ name: '', rows: '', benches: '', perBench: '2' });
  save();
  renderInputs();
});
['examName', 'examDate', 'examSession'].forEach(id =>
  $(id).addEventListener('input', e => {
    const key = { examName: 'name', examDate: 'date', examSession: 'session' }[id];
    state.exam[key] = e.target.value;
    save();
    if (plan) $('printHead').textContent = examLine();
  })
);
$('strict').addEventListener('change', e => {
  state.strict = e.target.checked;
  save();
  if (plan) runPlan();
});
$('planBtn').addEventListener('click', runPlan);
$('sampleBtn').addEventListener('click', () => {
  state = sample();
  save();
  renderInputs();
  runPlan();
});
$('clearBtn').addEventListener('click', () => {
  if (!confirm('Clear all branches and halls?')) return;
  state = blank();
  plan = null;
  save();
  renderInputs();
  $('result').hidden = true;
  $('emptyState').hidden = false;
  $('msg').textContent = '';
});

// ---------- planning ----------
function runPlan() {
  const msg = $('msg');
  const students = state.branches.reduce((n, b) => n + makeRolls(b).length, 0);
  const seats = state.halls.reduce(
    (n, h) =>
      n +
      (parseInt(h.rows, 10) || 0) *
        (parseInt(h.benches, 10) || 0) *
        (parseInt(h.perBench, 10) || 0),
    0
  );
  if (!students) {
    msg.textContent = 'Add at least one branch with a prefix and a range of roll numbers.';
    return;
  }
  if (!seats) {
    msg.textContent = 'Add at least one hall with rows, benches and seats per bench.';
    return;
  }
  msg.textContent = '';
  plan = planSeating(state.branches, state.halls, state.strict);
  renderResult();
  if (window.innerWidth < 900) $('output').scrollIntoView({ behavior: 'smooth' });
}

function examLine() {
  const e = state.exam;
  const date = e.date
    ? new Date(e.date + 'T00:00').toLocaleDateString('en-IN', {
        day: 'numeric',
        month: 'short',
        year: 'numeric'
      })
    : '';
  return [e.name || 'Exam seating plan', date, e.session].filter(Boolean).join(' · ');
}

function renderResult() {
  $('emptyState').hidden = true;
  $('result').hidden = false;
  $('found').textContent = '';
  $('printHead').textContent = examLine();

  const used = plan.halls.filter(h => h.used > 0).length;
  const stats = [
    [plan.total, 'Students'],
    [plan.seated, 'Seated'],
    [`${used} of ${plan.halls.length}`, 'Halls used'],
    [plan.capacity, 'Seats in all halls'],
    state.strict
      ? [plan.emptySeats, 'Seats left empty by the rule']
      : [plan.ruleBreaks, 'Same branch side by side', plan.ruleBreaks > 0]
  ];
  if (plan.notSeated) stats.push([plan.notSeated, 'Not seated: add more seats or halls', true]);
  $('stats').innerHTML = stats
    .map(
      ([v, label, warn]) =>
        `<div class="stat${warn ? ' warn' : ''}"><b>${v}</b><span>${label}</span></div>`
    )
    .join('');

  $('notices').innerHTML = doorNotice(plan)
    .map(
      n => `
    <div class="notice"><h3>${esc(n.hall)}</h3>
      ${n.parts.map(noticeLine).join('')}
    </div>`
    )
    .join('');

  $('halls').innerHTML = plan.halls
    .filter(h => h.used > 0)
    .map(hallCard)
    .join('');
}

function noticeLine(p) {
  const colour = COLORS[p.b % COLORS.length];
  const range = `${esc(p.first)} – ${esc(p.last)} (${p.count})`;
  return `<p style="--c:${colour}"><i></i><span><b>${esc(p.branch)}</b>: ${range}</span></p>`;
}

function hallCard(hall) {
  const inHall = new Set();
  hall.grid.forEach(row =>
    row.forEach(c => {
      if (c && c.roll) inHall.add(c.b);
    })
  );
  const legend = [...inHall]
    .sort((a, b) => a - b)
    .map(
      b =>
        `<span style="--c:${COLORS[b % COLORS.length]}"><i></i>${esc(plan.branches[b].name)}</span>`
    )
    .join('');
  let cells = '';
  hall.grid.forEach((row, r) => {
    cells += `<div class="rowno">R${r + 1}</div>`;
    for (let bench = 0; bench < hall.benches; bench++) {
      cells += '<div class="bench">';
      for (let k = 0; k < hall.perBench; k++) {
        const s = bench * hall.perBench + k;
        const c = row[s];
        if (c && c.roll) {
          const where = `Row ${r + 1}, bench ${bench + 1}, ${seatName(k, hall.perBench).toLowerCase()}`;
          const cls = 'seat' + (c.broke ? ' broke' : '');
          const colour = COLORS[c.b % COLORS.length];
          const tip = `${esc(c.roll)} · ${esc(plan.branches[c.b].name)} · ${where}`;
          cells += `<div class="${cls}" style="--c:${colour}" data-roll="${esc(c.roll.toUpperCase())}" title="${tip}">`;
          cells += `${esc(c.roll)}</div>`;
        } else if (c && c.gap) {
          const tip = 'Left empty so that the same branch does not sit together';
          cells += `<div class="seat gap" title="${tip}">empty</div>`;
        } else {
          cells += '<div class="seat free">·</div>';
        }
      }
      cells += '</div>';
    }
  });
  const seats = hall.rows * hall.benches * hall.perBench;
  const columns = `auto repeat(${hall.benches}, minmax(min-content, 1fr))`;
  return `
    <article class="hall-card">
      <div class="hall-head">
        <h3>${esc(hall.name || 'Hall')}</h3><span>${hall.used} of ${seats} seats used</span>
      </div>
      <div class="hall-exam">${esc(examLine())}</div>
      <div class="legend">${legend}</div>
      <div class="board">FRONT · BOARD</div>
      <div class="scroll"><div class="grid" style="grid-template-columns: ${columns}">${cells}</div></div>
    </article>`;
}

// ---------- find my seat, print, CSV ----------
$('finder').addEventListener('submit', e => {
  e.preventDefault();
  if (!plan) return;
  const roll = $('findRoll').value.trim();
  const out = $('found');
  document.querySelectorAll('.seat.hit').forEach(el => el.classList.remove('hit'));
  const spot = findSeat(plan, roll);
  if (!spot) {
    out.className = 'found no';
    out.textContent = roll ? `${roll} is not in this plan.` : '';
    return;
  }
  out.className = 'found ok';
  const where = `${spot.hall} · Row ${spot.row} · Bench ${spot.bench} · ${spot.seat}`;
  out.textContent = `${roll.toUpperCase()} (${spot.branch}): ${where}`;
  const el = document.querySelector(`.seat[data-roll="${CSS.escape(roll.toUpperCase())}"]`);
  if (el) {
    el.classList.add('hit');
    el.scrollIntoView({ behavior: 'smooth', block: 'center', inline: 'center' });
  }
});
$('printBtn').addEventListener('click', () => window.print());
$('csvBtn').addEventListener('click', () => {
  if (!plan) return;
  const blob = new Blob(['\ufeff' + toCSV(plan)], { type: 'text/csv;charset=utf-8' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = 'seating-plan.csv';
  a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 1000);
});

// ---------- empty-state picture: a small checkerboard of seats ----------
(function drawEmptySeats() {
  const g = $('emptySeats');
  let svg = '';
  for (let r = 0; r < 4; r++)
    for (let c = 0; c < 8; c++) {
      const x = 14 + c * 25 + (c >= 4 ? 6 : 0),
        y = 36 + r * 25;
      const fill = (r + c) % 2 ? '#8ecae6' : '#ffb703';
      svg += `<rect x="${x}" y="${y}" width="20" height="18" rx="4" fill="${fill}"/>`;
    }
  g.innerHTML = svg;
})();

renderInputs();
if (
  state.branches.some(b => makeRolls(b).length) &&
  state.halls.some(h => parseInt(h.rows, 10) > 0)
)
  runPlan();
