// Callbacks -> Promises -> async/await, all doing the same job
function getMarksCb(id, cb) { setTimeout(() => cb(null, { id, marks: 86 }), 100); }

const getMarks = id => new Promise((resolve, reject) =>
  setTimeout(() => (id > 0 ? resolve({ id, marks: 86 }) : reject(new Error("bad id"))), 100));

getMarksCb(1, (err, r) => console.log("callback:", r));
getMarks(2).then(r => console.log("promise :", r)).catch(e => console.log(e.message));

(async () => {
  try {
    const r = await getMarks(3);
    console.log("await   :", r);
    await getMarks(-1);
  } catch (e) {
    console.log("caught  :", e.message);
  }
})();
