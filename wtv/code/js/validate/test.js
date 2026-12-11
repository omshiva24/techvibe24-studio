const { validate } = require("./rules.js");
const cases = [
  ["name", "Riya Sharma"], ["name", "R2"],
  ["email", "riya@example.com"], ["email", "riya@com"],
  ["mobile", "9876543210"], ["mobile", "5876543210"], ["mobile", "98765"],
  ["password", "Web@2026x"], ["password", "password123"],
];
for (const [f, v] of cases) console.log(f.padEnd(9), JSON.stringify(v).padEnd(20), validate(f, v));
