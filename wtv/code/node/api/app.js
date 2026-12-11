// app.js - REST API for students: Express + MongoDB
const express = require("express");
const { MongoClient, ObjectId } = require("mongodb");

const app = express();
app.use(express.json());                         // middleware: parse JSON request bodies
app.use(express.static("public"));               // middleware: serve the front-end files
app.use((req, res, next) => {                    // custom middleware: a tiny logger
  console.log(`${req.method} ${req.url}`);
  next();
});

const client = new MongoClient(process.env.MONGO_URL || "mongodb://127.0.0.1:27017");
let students;                                    // the MongoDB collection

function validate(body) {
  const errors = [];
  if (!body.name || body.name.trim().length < 3) errors.push("name needs 3+ characters");
  if (!["CSE", "IT", "ECE"].includes(body.branch)) errors.push("branch must be CSE, IT or ECE");
  if (typeof body.cgpa !== "number" || body.cgpa < 0 || body.cgpa > 10) errors.push("cgpa must be 0-10");
  return errors;
}

// GET /api/students?branch=CSE&sort=cgpa   -> list (filter + sort)
app.get("/api/students", async (req, res) => {
  const filter = req.query.branch ? { branch: req.query.branch } : {};
  const sort = req.query.sort === "cgpa" ? { cgpa: -1 } : { name: 1 };
  res.json(await students.find(filter).sort(sort).toArray());
});

// GET /api/students/:id   -> one student
app.get("/api/students/:id", async (req, res) => {
  if (!ObjectId.isValid(req.params.id)) return res.status(400).json({ error: "bad id" });
  const s = await students.findOne({ _id: new ObjectId(req.params.id) });
  s ? res.json(s) : res.status(404).json({ error: "not found" });
});

// POST /api/students   -> create
app.post("/api/students", async (req, res) => {
  const errors = validate(req.body);
  if (errors.length) return res.status(400).json({ errors });
  const doc = { name: req.body.name.trim(), branch: req.body.branch, cgpa: req.body.cgpa };
  const result = await students.insertOne(doc);
  res.status(201).json({ _id: result.insertedId, ...doc });
});

// PUT /api/students/:id   -> update
app.put("/api/students/:id", async (req, res) => {
  const errors = validate(req.body);
  if (errors.length) return res.status(400).json({ errors });
  const r = await students.updateOne({ _id: new ObjectId(req.params.id) },
    { $set: { name: req.body.name, branch: req.body.branch, cgpa: req.body.cgpa } });
  r.matchedCount ? res.json({ updated: r.modifiedCount }) : res.status(404).json({ error: "not found" });
});

// DELETE /api/students/:id   -> delete
app.delete("/api/students/:id", async (req, res) => {
  const r = await students.deleteOne({ _id: new ObjectId(req.params.id) });
  r.deletedCount ? res.status(204).end() : res.status(404).json({ error: "not found" });
});

app.use((req, res) => res.status(404).json({ error: "no such route" }));     // 404 handler
app.use((err, req, res, next) => res.status(500).json({ error: err.message })); // error handler

async function start() {
  await client.connect();
  students = client.db("college").collection("students");
  const port = process.env.PORT || 3000;
  app.listen(port, () => console.log(`API ready on http://localhost:${port}`));
}
start();
