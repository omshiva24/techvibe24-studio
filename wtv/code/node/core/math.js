// math.js - a CommonJS module: export what other files may use
function add(a, b) { return a + b; }
function percent(part, total) { return Math.round((part / total) * 1000) / 10; }
module.exports = { add, percent };
