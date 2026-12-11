// JavaScript basics: run with  node basics.js
// 1. var vs let vs const
console.log("hoisted var:", early);   // var is hoisted: undefined, no error
var early = "now set";
try { console.log(later); } catch (e) { console.log("let before declaration:", e.name); }
let later = "TDZ over";
let count = 1;            // block-scoped, can change
const PI = 3.14;          // block-scoped, cannot be reassigned
{ let count = 99; var leak = "var ignores blocks"; }
console.log("count outside block:", count, "|", leak);
try { PI = 3; } catch (e) { console.log("const:", e.constructor.name); }

// 2. the 8 data types
const values = [42, 3.5, "text", true, null, undefined, 10n,
                Symbol("id"), { a: 1 }, [1, 2], function () {}];
console.log(values.map(v => typeof v).join(", "));

// 3. operators
console.log("7 / 2 =", 7 / 2, "| 7 % 2 =", 7 % 2, "| 2 ** 10 =", 2 ** 10);
let x = 5; console.log("x++ =", x++, "then x =", x, "| ++x =", ++x);
console.log("&&:", true && "yes", "| ||:", null || "default", "| 0 || 10:", 0 || 10,
            "| 0 ?? 10:", 0 ?? 10, "| ternary:", 9 > 5 ? "big" : "small");

// 4. control flow: grade with if/else, switch, loops
function grade(m) {
  if (m >= 90) return "O";
  else if (m >= 80) return "A+";
  else if (m >= 70) return "A";
  else return "B";
}
for (const m of [93, 86, 74, 60]) process.stdout.write(m + ":" + grade(m) + " ");
console.log();
const day = 3;
switch (day) {
  case 1: console.log("Mon"); break;
  case 3: console.log("switch: Wed"); break;
  default: console.log("other day");
}
let i = 0, sum = 0;
while (i < 5) { i++; if (i === 3) continue; sum += i; }   // skips 3
console.log("while sum without 3:", sum);
