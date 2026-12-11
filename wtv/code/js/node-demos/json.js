// JSON: run with  node json.js
const student = { name: "Riya", cgpa: 9.1, skills: ["HTML", "PHP"], placed: true };
const text = JSON.stringify(student);          // object -> JSON string
console.log(text, "| type:", typeof text);
const back = JSON.parse(text);                 // JSON string -> object
console.log(back.skills[1], "| type:", typeof back);
console.log(JSON.stringify({ a: 1, b: [1, 2] }, null, 2));
try { JSON.parse("{name: 'Riya'}"); }          // keys need "double quotes"
catch (e) { console.log("invalid JSON:", e.name); }
console.log(JSON.stringify({ when: new Date(Date.UTC(2026, 11, 11)), f() {}, u: undefined }));
