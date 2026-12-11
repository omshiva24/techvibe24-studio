// client.js - the browser side: fetch() talks to the REST API with JSON
const API = "/api/students";

async function load() {
  const res = await fetch(API + "?sort=cgpa");                     // GET
  const list = await res.json();
  document.getElementById("rows").innerHTML = "";
  for (const s of list) {
    const tr = document.createElement("tr");
    tr.innerHTML = "<td></td><td></td><td></td><td><button>Delete</button></td>";
    tr.cells[0].textContent = s.name; tr.cells[1].textContent = s.branch; tr.cells[2].textContent = s.cgpa;
    tr.querySelector("button").onclick = async () => {
      await fetch(`${API}/${s._id}`, { method: "DELETE" });         // DELETE
      load();
    };
    document.getElementById("rows").appendChild(tr);
  }
}

document.getElementById("f").addEventListener("submit", async e => {
  e.preventDefault();
  const f = e.target;
  const body = { name: f.name.value, branch: f.branch.value, cgpa: Number(f.cgpa.value) };
  const res = await fetch(API, {                                    // POST
    method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body),
  });
  const data = await res.json();
  document.getElementById("msg").textContent = res.ok ? "" : data.errors.join(", ");
  if (res.ok) { f.reset(); load(); }
});

load();
