const log = msg => { document.getElementById("log").textContent += msg + "\n"; };

// 1. select elements
const title = document.getElementById("title");
const info = document.querySelector(".info");
const buttons = document.querySelectorAll("button");
log(`selected: <${title.tagName}>, .${info.className}, ${buttons.length} buttons`);

// 2. change content and style
title.textContent = "Web Club 2026";      // text only (safe)
title.style.color = "#0f766e";            // inline style
title.classList.add("big");               // add a CSS class

// 3. click event: create and add an element
let count = 0;
document.getElementById("add").addEventListener("click", () => {
  count++;
  document.getElementById("count").textContent = count;
  const li = document.createElement("li");
  li.textContent = `Member ${count}`;
  document.getElementById("list").appendChild(li);
});

// 4. event delegation: ONE listener on <ul> handles every <li>
document.getElementById("list").addEventListener("click", e => {
  if (e.target.tagName === "LI") {
    e.target.remove();
    log(`delegation: removed ${e.target.textContent}`);
  }
});

// 5. capturing (true) runs first, then the target, then bubbling
const outer = document.getElementById("outer");
outer.addEventListener("click", () => log("1 outer (capture)"), true);
document.getElementById("inner")
  .addEventListener("click", () => log("2 inner (target)"));
outer.addEventListener("click", () => log("3 outer (bubble)"));

// 6. stop the browser's default action
document.getElementById("link").addEventListener("click", e => {
  e.preventDefault();
  log("link: default prevented, page not changed");
});

// 7. pop-up boxes: prompt, confirm, alert
document.getElementById("ask").addEventListener("click", () => {
  const name = prompt("Your name?", "guest");    // text or null
  const ok = confirm(`Join as ${name}?`);         // true or false
  alert(ok ? `Welcome, ${name}!` : "Maybe later");
  log(`pop-ups: prompt -> ${name}, confirm -> ${ok}`);
});

// 8. BOM: the browser window
log(`BOM: ${location.protocol} | ${navigator.language} | ${innerWidth}px wide`);
