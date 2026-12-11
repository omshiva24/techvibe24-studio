// modules.js - require() a local module and two built-in modules
const { add, percent } = require("./math");
const os = require("os");
const path = require("path");
console.log("add(2, 3) =", add(2, 3));
console.log("percent(43, 50) =", percent(43, 50) + "%");
console.log("path.extname('report.pdf') =", path.extname("report.pdf"));
console.log("platform:", os.platform(), "| CPUs:", os.cpus().length > 0 ? "yes" : "no");
