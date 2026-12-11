// files.js - non-blocking file I/O: callback style and promise style
const fs = require("fs");
const fsp = require("fs/promises");

fs.writeFileSync("notes.txt", "HTML\nCSS\nJavaScript\n");
console.log("1. start reading (callback)");
fs.readFile("notes.txt", "utf8", (err, data) => {              // error-first callback
  if (err) return console.error(err);
  console.log("3. callback got", data.trim().split("\n").length, "lines");
});
console.log("2. Node did not wait: this prints before the file is read");

(async () => {
  const text = await fsp.readFile("notes.txt", "utf8");
  console.log("4. await got:", text.trim().replace(/\n/g, ", "));
  await fsp.unlink("notes.txt");
})();
