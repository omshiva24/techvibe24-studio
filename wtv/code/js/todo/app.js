// ---------- state: an array of tasks, saved in localStorage ----------
let tasks = JSON.parse(localStorage.getItem("tasks")) || [];
let filter = "all";

const form = document.getElementById("add-form");
const input = document.getElementById("task");
const list = document.getElementById("list");

function save() {
  localStorage.setItem("tasks", JSON.stringify(tasks));
}

// ---------- render: rebuild the list from the array (DOM manipulation) ----------
function render() {
  list.innerHTML = "";
  const shown = tasks.filter(t => filter === "all" || (filter === "done") === t.done);
  for (const t of shown) {
    const li = document.createElement("li");
    li.className = t.done ? "done" : "";
    li.innerHTML = `<input type="checkbox" ${t.done ? "checked" : ""}>
                    <span></span><button class="del">Delete</button>`;
    li.querySelector("span").textContent = t.text;   // textContent: safe from XSS
    li.dataset.id = t.id;
    list.appendChild(li);
  }
  const open = tasks.filter(t => !t.done).length;
  document.getElementById("count").textContent = `${open} of ${tasks.length} tasks left`;
}

// ---------- events ----------
form.addEventListener("submit", e => {
  e.preventDefault();                       // stop the page from reloading
  const text = input.value.trim();
  if (!text) return;
  tasks.push({ id: Date.now(), text, done: false });
  input.value = "";
  save(); render();
});

list.addEventListener("click", e => {      // event delegation: one listener for all items
  const id = Number(e.target.closest("li")?.dataset.id);
  if (e.target.matches(".del")) tasks = tasks.filter(t => t.id !== id);
  if (e.target.matches("input")) tasks = tasks.map(t => t.id === id ? { ...t, done: !t.done } : t);
  save(); render();
});

document.querySelector(".filters").addEventListener("click", e => {
  if (!e.target.dataset.filter) return;
  filter = e.target.dataset.filter;
  document.querySelectorAll(".filters button").forEach(b => b.classList.toggle("active", b === e.target));
  render();
});

// ---------- fetch + async/await: load a study tip from a JSON file ----------
async function loadTip() {
  try {
    const res = await fetch("tips.json");
    if (!res.ok) throw new Error("HTTP " + res.status);
    const tips = await res.json();
    document.getElementById("tip").textContent = "Tip: " + tips[new Date().getDate() % tips.length];
  } catch (err) {
    document.getElementById("tip").textContent = "Could not load tips (" + err.message + ")";
  }
}

render();
loadTip();
