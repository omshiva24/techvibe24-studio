const out = document.getElementById("out");
const show = msg => { out.textContent += msg + "\n"; };

// 1. XMLHttpRequest: classic AJAX
document.getElementById("xhr").addEventListener("click", () => {
  const xhr = new XMLHttpRequest();
  show(`readyState ${xhr.readyState}: UNSENT`);
  xhr.onreadystatechange = () => {
    const extra = xhr.readyState === 4 ? `, status ${xhr.status}` : "";
    show(`readyState ${xhr.readyState}${extra}`);
    if (xhr.readyState === 4 && xhr.status === 200) {
      const data = JSON.parse(xhr.responseText);
      show(`XHR: got ${data.length} students`);
    }
  };
  xhr.open("GET", "students.json");   // async by default
  xhr.send();
});

// 2. fetch + async/await: modern AJAX
document.getElementById("fetch").addEventListener("click", async () => {
  try {
    const res = await fetch("students.json");
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const data = await res.json();
    const top = data.sort((a, b) => b.cgpa - a.cgpa)[0];
    show(`fetch: top student is ${top.name} (${top.cgpa})`);
    const missing = await fetch("missing.json");
    show(`fetch missing.json: status ${missing.status}, ok = ${missing.ok}`);
  } catch (e) {
    show(`error: ${e.message}`);
  }
});

// 3. jQuery: shorter syntax
$("#jq").on("click", () => {
  $.getJSON("students.json", data => {
    show(`jQuery: ${data.filter(s => s.branch === "CSE").length} CSE students`);
    $("#jq").text("Loaded!").css("background", "#a7f3d0");
  });
});
