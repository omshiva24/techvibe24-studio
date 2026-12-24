// Attendance Planner · © 2026 P Om Shiva. All rights reserved.

const list = document.getElementById('list');
const overall = document.getElementById('overall');
const targetInput = document.getElementById('target');
const addForm = document.getElementById('addForm');
const addError = document.getElementById('addError');
const cardTemplate = document.getElementById('card');
const SAVE_KEY = 'attendance-planner';

let subjects = [];        // [{ id, name, attended, total }]
let target = 75;          // percent
const history = {};       // id -> earlier { attended, total } values, for Undo

// ---------- 1. THE MATHS ----------
// A = classes attended, T = classes held, t = target (0.75 for 75%)
// Safe:  you can miss x more classes while A / (T + x) >= t   ->  x = floor(A / t - T)
// Below: you must attend y more classes so (A + y) / (T + y) >= t   ->  y = ceil((t*T - A) / (1 - t))
function plan(A, T, targetPercent) {
  const t = targetPercent / 100;
  if (T === 0) return { state: 'new', text: 'No classes yet. Tap Present or Absent after your first class.' };

  const pct = (A / T) * 100;
  if (A / T >= t) {
    const canMiss = Math.floor(A / t - T + 1e-9);
    if (canMiss === 0) return { pct, state: 'edge', text: `Careful! You are right on ${targetPercent}%. Don't miss the next class.` };
    return { pct, state: 'safe', text: `Safe. You can miss the next ${canMiss} class${canMiss > 1 ? 'es' : ''} and still stay at ${targetPercent}% or above.` };
  }
  if (t >= 1) return { pct, state: 'danger', text: `You can't reach 100% any more. Attend every class from now.` };
  const mustAttend = Math.ceil((t * T - A) / (1 - t) - 1e-9);
  return { pct, state: 'danger', text: `Attend the next ${mustAttend} class${mustAttend > 1 ? 'es' : ''} in a row to get back to ${targetPercent}%.` };
}

// ---------- 2. SHOW EVERYTHING ----------
function render() {
  list.innerHTML = '';
  for (const s of subjects) {
    const card = cardTemplate.content.firstElementChild.cloneNode(true);
    const result = plan(s.attended, s.total, target);
    card.classList.add(result.state);
    card.querySelector('.name').textContent = s.name;
    card.querySelector('.pct').textContent = s.total ? result.pct.toFixed(1) + '%' : '–';
    card.querySelector('.count').textContent = `${s.attended} of ${s.total} classes`;
    card.querySelector('.fill').style.width = (s.total ? result.pct : 0) + '%';
    card.querySelector('.mark').style.left = target + '%';
    card.querySelector('.status').textContent = result.text;
    card.querySelector('.present').onclick = () => mark(s, true);
    card.querySelector('.absent').onclick = () => mark(s, false);
    card.querySelector('.undo').onclick = () => undo(s);
    card.querySelector('.undo').disabled = !(history[s.id] && history[s.id].length);
    card.querySelector('.remove').onclick = () => removeSubject(s);
    list.appendChild(card);
  }
  showOverall();
}

function showOverall() {
  if (!subjects.length) { overall.innerHTML = ''; return; }
  const A = subjects.reduce((sum, s) => sum + s.attended, 0);
  const T = subjects.reduce((sum, s) => sum + s.total, 0);
  const danger = subjects.filter(s => plan(s.attended, s.total, target).state === 'danger').length;
  overall.innerHTML = `Overall <b>${T ? ((A / T) * 100).toFixed(1) + '%' : '–'}</b> · ${A} of ${T} classes<br>` +
    (danger ? `⚠ ${danger} subject${danger > 1 ? 's' : ''} below ${target}%` : `✓ Every subject is at ${target}% or above`);
}

// ---------- 3. PRESENT, ABSENT, UNDO, REMOVE ----------
function mark(s, present) {
  (history[s.id] = history[s.id] || []).push({ attended: s.attended, total: s.total });
  s.total += 1;
  if (present) s.attended += 1;
  save(); render();
}

function undo(s) {
  const last = history[s.id] && history[s.id].pop();
  if (!last) return;
  s.attended = last.attended; s.total = last.total;
  save(); render();
}

function removeSubject(s) {
  if (!confirm(`Remove ${s.name}?`)) return;
  subjects = subjects.filter(x => x.id !== s.id);
  save(); render();
}

// ---------- 4. ADD A SUBJECT (with checks) ----------
addForm.addEventListener('submit', e => {
  e.preventDefault();
  const data = new FormData(addForm);
  const name = data.get('name').trim();
  const attended = Number(data.get('attended'));
  const total = Number(data.get('total'));
  if (!name) return showError('Type a subject name.');
  if (!Number.isInteger(attended) || !Number.isInteger(total) || attended < 0 || total < 0) return showError('Use whole numbers, 0 or more.');
  if (attended > total) return showError('Attended classes can\'t be more than classes held.');
  subjects.push({ id: Date.now(), name, attended, total });
  addForm.reset(); showError('');
  save(); render();
});
addForm.addEventListener('input', () => showError(''));
function showError(message) { addError.textContent = message; }

document.getElementById('sample').addEventListener('click', () => {
  const t = Date.now();
  subjects.push(
    { id: t + 1, name: 'Operating Systems', attended: 30, total: 36 },
    { id: t + 2, name: 'DBMS', attended: 24, total: 34 },
    { id: t + 3, name: 'Computer Networks', attended: 27, total: 36 },
    { id: t + 4, name: 'Compiler Design', attended: 22, total: 28 }
  );
  save(); render();
});

// ---------- 5. TARGET % ----------
targetInput.addEventListener('input', () => {
  const value = Number(targetInput.value);
  if (value >= 1 && value <= 100) { target = value; save(); render(); }
});

// ---------- 6. SAVE IN THIS BROWSER ----------
function save() {
  try { localStorage.setItem(SAVE_KEY, JSON.stringify({ target, subjects })); }
  catch (e) { /* storage full or blocked: the app still works */ }
}
function load() {
  try {
    const data = JSON.parse(localStorage.getItem(SAVE_KEY)) || {};
    if (Array.isArray(data.subjects)) subjects = data.subjects;
    if (data.target) target = data.target;
  } catch (e) { /* bad data: start fresh */ }
  targetInput.value = target;
}

load();
render();
