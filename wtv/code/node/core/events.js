// events.js - EventEmitter: the heart of Node.js
const EventEmitter = require("events");
class Exam extends EventEmitter {}
const exam = new Exam();

exam.on("submit", (name, marks) => console.log(`listener 1: ${name} scored ${marks}`));
exam.on("submit", (name, marks) => { if (marks >= 90) console.log(`listener 2: ${name} gets an O grade!`); });
exam.once("start", () => console.log("exam started (once listener)"));

exam.emit("start");
exam.emit("start");                         // ignored: 'once' listener already removed
exam.emit("submit", "Riya", 93);
exam.emit("submit", "Arjun", 78);
console.log("listeners for submit:", exam.listenerCount("submit"));
