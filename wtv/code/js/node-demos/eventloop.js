// Event loop: predict the order, then run with  node eventloop.js
console.log("1: script start");

setTimeout(() => console.log("2: setTimeout (macrotask)"), 0);

Promise.resolve().then(() => console.log("3: promise.then (microtask)"));

(async () => {
  console.log("4: async function body runs now");
  await null;
  console.log("5: after await (microtask)");
})();

console.log("6: script end");
