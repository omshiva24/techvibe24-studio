<?php
require "db.php";
if (empty($_SESSION["user"])) { header("Location: login.php"); exit; }      // protect the page

if ($_SERVER["REQUEST_METHOD"] === "POST") {
    check_csrf();
    if (($_POST["action"] ?? "") === "add") {                                 // CREATE
        $stmt = $pdo->prepare("INSERT INTO students (roll, name, branch, cgpa) VALUES (?, ?, ?, ?)");
        $stmt->execute([$_POST["roll"], $_POST["name"], $_POST["branch"], (float) $_POST["cgpa"]]);
    }
    if (($_POST["action"] ?? "") === "update") {                              // UPDATE
        $pdo->prepare("UPDATE students SET cgpa = ? WHERE id = ?")->execute([(float) $_POST["cgpa"], (int) $_POST["id"]]);
    }
    if (($_POST["action"] ?? "") === "delete") {                              // DELETE
        $pdo->prepare("DELETE FROM students WHERE id = ?")->execute([(int) $_POST["id"]]);
    }
    header("Location: dashboard.php");                                         // Post/Redirect/Get
    exit;
}
$rows = $pdo->query("SELECT * FROM students ORDER BY cgpa DESC")->fetchAll();   // READ
$token = csrf_token();
page_top("Student dashboard");
echo "<p>Welcome, <b>" . e($_SESSION["user"]) . "</b> · <a href='logout.php'>Log out</a></p>";
?>
<table>
  <tr><th>Roll</th><th>Name</th><th>Branch</th><th>CGPA</th><th></th></tr>
  <?php foreach ($rows as $r): ?>
  <tr>
    <td><?= e($r["roll"]) ?></td><td><?= e($r["name"]) ?></td><td><?= e($r["branch"]) ?></td>
    <td><?= number_format($r["cgpa"], 2) ?></td>
    <td><form method="post" class="inline">
          <input type="hidden" name="csrf" value="<?= $token ?>">
          <input type="hidden" name="id" value="<?= $r["id"] ?>">
          <button name="action" value="delete" class="danger">Delete</button></form></td>
  </tr>
  <?php endforeach; ?>
</table>
<h2>Add a student</h2>
<form method="post" class="row">
  <input type="hidden" name="csrf" value="<?= $token ?>">
  <input name="roll" placeholder="Roll no" required>
  <input name="name" placeholder="Name" required>
  <select name="branch"><option>CSE</option><option>IT</option><option>ECE</option></select>
  <input name="cgpa" type="number" step="0.01" min="0" max="10" placeholder="CGPA" required>
  <button name="action" value="add">Add</button>
</form>
<?php page_end(); ?>
