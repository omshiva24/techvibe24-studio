// Type coercion: run with  node coercion.js
const rows = [
  ['"5" + 3', "5" + 3], ['"5" - 3', "5" - 3], ['"5" * "2"', "5" * "2"], ["true + 1", true + 1],
  ['"5" == 5', "5" == 5], ['"5" === 5', "5" === 5], ["null == undefined", null == undefined],
  ["null === undefined", null === undefined], ["NaN === NaN", NaN === NaN], ["0.1 + 0.2", 0.1 + 0.2],
  ["typeof null", typeof null], ["typeof []", typeof []], ["typeof function(){}", typeof function () {}],
];
for (const [expr, val] of rows) console.log(expr.padEnd(22), "->", JSON.stringify(val));
