// Functions: run with  node functions.js
function add(a, b) { return a + b; }               // declaration (hoisted)
const sub = function (a, b) { return a - b; };     // expression
const mul = (a, b) => a * b;                       // arrow function
const greet = (name = "student") => `Hello, ${name}!`;   // default + template
console.log(add(2, 3), sub(9, 4), mul(6, 7), greet(), greet("Riya"));

const total = (...marks) => marks.reduce((s, m) => s + m, 0);   // rest
const list = [78, 91, 85];
console.log("rest:", total(...list), "| spread max:", Math.max(...list)); // spread

// closure: the inner function remembers count
function makeCounter() {
  let count = 0;
  return () => ++count;
}
const next = makeCounter();
console.log("closure:", next(), next(), next());

// higher-order functions: map, filter, reduce
const students = [{ name: "Riya", cgpa: 9.1 }, { name: "Arjun", cgpa: 8.4 },
                  { name: "Meera", cgpa: 9.6 }];
const names = students.map(s => s.name);
const toppers = students.filter(s => s.cgpa >= 9).map(s => s.name);
const avg = students.reduce((s, x) => s + x.cgpa, 0) / students.length;
console.log("map:", names, "| filter:", toppers, "| avg:", avg.toFixed(2));

// callback: a function passed to another function
function checkPass(marks, done) { done(marks >= 40 ? "pass" : "fail"); }
checkPass(72, result => console.log("callback got:", result));
