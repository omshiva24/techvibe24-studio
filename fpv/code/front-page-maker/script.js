// Front Page Maker – script.js
// Copyright (c) 2026 P Om Shiva. All rights reserved.

const form = document.getElementById('form');
const page = document.getElementById('page');
const wrap = document.getElementById('wrap');
const logo = document.getElementById('logo');
const SAVE_KEY = 'front-page-maker';

// Remember each preview hint ("Your name", ...) before we change it
document.querySelectorAll('[data-bind]').forEach(el => {
  el.dataset.hint = el.textContent;
});

// 2026-12-22  ->  22-12-2026
function formatDate(value) {
  if (!value) return '';
  const [y, m, d] = value.split('-');
  return `${d}-${m}-${y}`;
}

// 1. LIVE PREVIEW: copy every form value into its [data-bind] element
function render() {
  const data = new FormData(form);
  document.querySelectorAll('[data-bind]').forEach(el => {
    const key = el.dataset.bind;
    let value = (data.get(key) || '').trim();
    if (key === 'date') value = formatDate(value);
    el.textContent = value || el.dataset.hint;
    el.classList.toggle('empty', !value);
  });
  page.className = 'page ' + data.get('theme');
}

// 2. SAVE in this browser (localStorage), so the form is filled next time
function save() {
  const data = Object.fromEntries(new FormData(form));
  if (logo.src.startsWith('data:')) data.logo = logo.src;
  try { localStorage.setItem(SAVE_KEY, JSON.stringify(data)); }
  catch (e) { /* storage full or blocked: the app still works */ }
}

function load() {
  let data = {};
  try { data = JSON.parse(localStorage.getItem(SAVE_KEY)) || {}; }
  catch (e) { data = {}; }
  for (const [key, value] of Object.entries(data)) {
    const field = form.elements[key];   // works for inputs, selects and radio groups
    if (field) field.value = value;
  }
  if (data.logo) showLogo(data.logo);
}

// 3. LOGO: read the chosen image as a data URL and show it
function showLogo(src) {
  logo.src = src;
  logo.hidden = false;
}
document.getElementById('logoInput').addEventListener('change', e => {
  const file = e.target.files[0];
  if (!file) return;
  const reader = new FileReader();
  reader.onload = () => { showLogo(reader.result); save(); };
  reader.readAsDataURL(file);
});

// 4. FIT the 210 mm page inside the screen (shrink it on phones)
function fit() {
  page.style.transform = 'none';
  const scale = Math.min(1, wrap.clientWidth / page.offsetWidth);
  page.style.transform = `scale(${scale})`;
  wrap.style.height = page.offsetHeight * scale + 'px';
}

// 5. BUTTONS
document.getElementById('printBtn').addEventListener('click', () => window.print());
document.getElementById('clearBtn').addEventListener('click', () => {
  if (!confirm('Clear all details?')) return;
  form.reset();
  logo.hidden = true;
  logo.removeAttribute('src');
  localStorage.removeItem(SAVE_KEY);
  render();
});

// Run render + save whenever anything in the form changes
form.addEventListener('input', () => { render(); save(); });
window.addEventListener('resize', fit);

load();
render();
fit();
