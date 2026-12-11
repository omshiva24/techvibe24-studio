// server.js - a web server with only the built-in http module (no Express)
const http = require("http");
const students = [{ id: 1, name: "Riya", cgpa: 9.1 }, { id: 2, name: "Arjun", cgpa: 8.4 }];

const server = http.createServer((req, res) => {
  const url = new URL(req.url, `http://${req.headers.host}`);
  if (req.method === "GET" && url.pathname === "/") {
    res.writeHead(200, { "Content-Type": "text/html" });
    res.end("<h1>Hello from Node.js</h1>");
  } else if (req.method === "GET" && url.pathname === "/api/students") {
    res.writeHead(200, { "Content-Type": "application/json" });
    res.end(JSON.stringify(students));
  } else {
    res.writeHead(404, { "Content-Type": "text/plain" });
    res.end("Not found");
  }
});

const PORT = process.env.PORT || 3000;
server.listen(PORT, () => console.log(`Server running at http://localhost:${PORT}/`));
module.exports = server;
