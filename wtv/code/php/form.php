<?php
// form.php - one page shows the form (GET) and handles it (POST)
$errors = []; $name = "";
if ($_SERVER["REQUEST_METHOD"] === "POST") {
    $name   = trim($_POST["name"] ?? "");
    $branch = $_POST["branch"] ?? "";
    $cgpa   = filter_var($_POST["cgpa"] ?? "", FILTER_VALIDATE_FLOAT);
    if (strlen($name) < 3) $errors[] = "Name must have 3+ characters";
    if (!in_array($branch, ["CSE", "IT", "ECE"])) $errors[] = "Choose a valid branch";
    if ($cgpa === false || $cgpa < 0 || $cgpa > 10) $errors[] = "CGPA must be 0 to 10";
    if (!$errors) {
        exit("Saved: " . htmlspecialchars($name) . " ($branch, CGPA $cgpa)\n");
    }
}
$q = htmlspecialchars($_GET["q"] ?? "");      // a GET parameter from the URL
?>
<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><title>PHP form</title></head>
<body>
<?php if ($q): ?>  <p>You searched for: <?= $q ?></p>
<?php endif; foreach ($errors as $err): ?>  <p class="err"><?= $err ?></p>
<?php endforeach; ?>
  <form method="post">
    <input name="name" value="<?= htmlspecialchars($name) ?>" placeholder="Name">
    <select name="branch"><option>CSE</option><option>IT</option><option>ECE</option></select>
    <input name="cgpa" placeholder="CGPA"> <button>Save</button>
  </form>
</body></html>
