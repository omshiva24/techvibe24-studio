// Objects, classes, built-ins and errors: run with  node objects.js
const riya = {
  name: "Riya", cgpa: 9.1, skills: ["HTML", "CSS"],
  intro() { return `${this.name} (${this.cgpa})`; },   // method uses this
};
riya.year = 3; delete riya.skills;                       // add + remove
console.log(riya.intro(), Object.keys(riya));

class Student {
  static count = 0;
  constructor(name, cgpa) { this.name = name; this.cgpa = cgpa; Student.count++; }
  get grade() { return this.cgpa >= 9 ? "O" : "A+"; }
  toString() { return `${this.name}: ${this.grade}`; }
}
class PGStudent extends Student {
  constructor(name, cgpa, guide) { super(name, cgpa); this.guide = guide; }
}
const m = new PGStudent("Meera", 9.6, "Dr. Rao");
console.log(String(m), "| guide:", m.guide, "| count:", Student.count,
            "| instanceof Student:", m instanceof Student);
console.log("prototype chain:", Object.getPrototypeOf(PGStudent.prototype) === Student.prototype);

const { name, cgpa = 0 } = m;              // object destructuring
const [first, ...rest] = [10, 20, 30];     // array destructuring
console.log("destructuring:", name, cgpa, first, rest);

// built-in objects
console.log("String:", "web tech".toUpperCase(), "web tech".split(" "), " pad ".trim());
console.log("Math:", Math.round(4.5), Math.floor(4.9), Math.ceil(4.1), Math.max(3, 8));
const d = new Date(2026, 11, 11);          // months start at 0: 11 = December
console.log("Date:", d.toDateString(), "| day of week:", d.getDay());
console.log("Array sort:", [10, 9, 100].sort(), "vs", [10, 9, 100].sort((a, b) => a - b));

// exceptions
class MarksError extends Error {
  constructor(msg) { super(msg); this.name = "MarksError"; }
}
function check(marks) {
  if (marks < 0 || marks > 100) throw new MarksError(`invalid marks: ${marks}`);
  return marks;
}
try { check(120); }
catch (e) { console.log("caught", e.name, "->", e.message); }
finally { console.log("finally always runs"); }
