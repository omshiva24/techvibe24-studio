// mongo_ops.js - MongoDB CRUD, sort, query and join ($lookup) with the Node.js driver
const { MongoClient } = require("mongodb");

(async () => {
  const client = await new MongoClient(process.env.MONGO_URL || "mongodb://127.0.0.1:27017").connect();
  const db = client.db("demo");                                  // create database (on first write)
  await db.dropDatabase();
  const students = db.collection("students");                    // create collection
  const courses = db.collection("courses");

  await students.insertMany([                                     // INSERT
    { roll: "21CS101", name: "Riya", branch: "CSE", cgpa: 9.1, course: "WT" },
    { roll: "21IT204", name: "Arjun", branch: "IT", cgpa: 8.4, course: "DBMS" },
    { roll: "21CS117", name: "Meera", branch: "CSE", cgpa: 9.6, course: "WT" },
    { roll: "21EC309", name: "Kiran", branch: "ECE", cgpa: 7.8, course: "CN" },
  ]);
  await courses.insertMany([
    { code: "WT", title: "Web Technology", credits: 4 },
    { code: "DBMS", title: "Database Systems", credits: 4 },
    { code: "CN", title: "Computer Networks", credits: 3 },
  ]);
  console.log("count:", await students.countDocuments());

  const query = await students.find({ cgpa: { $gt: 8.5 } }, { projection: { _id: 0, name: 1, cgpa: 1 } }).toArray();
  console.log("QUERY cgpa > 8.5:", JSON.stringify(query));     // QUERY with an operator

  const sorted = await students.find({}, { projection: { _id: 0, name: 1 } }).sort({ cgpa: -1 }).limit(3).toArray();
  console.log("SORT top 3:", sorted.map(s => s.name).join(", "));

  await students.updateOne({ roll: "21IT204" }, { $set: { cgpa: 8.7 } });   // UPDATE
  await students.updateMany({ branch: "CSE" }, { $inc: { cgpa: 0.1 } });
  const riya = await students.findOne({ roll: "21CS101" });
  console.log("UPDATE: Arjun ->", (await students.findOne({ roll: "21IT204" })).cgpa, "| Riya ->", riya.cgpa.toFixed(1));

  await students.deleteOne({ roll: "21EC309" });                // DELETE
  console.log("DELETE: count now", await students.countDocuments());

  const joined = await students.aggregate([                       // JOIN with $lookup
    { $lookup: { from: "courses", localField: "course", foreignField: "code", as: "c" } },
    { $unwind: "$c" },
    { $project: { _id: 0, name: 1, course: "$c.title", credits: "$c.credits" } },
    { $sort: { name: 1 } },
  ]).toArray();
  console.log("JOIN ($lookup):"); for (const j of joined) console.log("  ", JSON.stringify(j));

  await client.close();
})();
