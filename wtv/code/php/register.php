<?php
require "db.php";
$errors = [];
if ($_SERVER["REQUEST_METHOD"] === "POST") {
    $name  = trim($_POST["name"] ?? "");
    $email = trim($_POST["email"] ?? "");
    $pass  = $_POST["password"] ?? "";
    if (strlen($name) < 3)                          $errors[] = "Name must have 3+ characters";
    if (!filter_var($email, FILTER_VALIDATE_EMAIL)) $errors[] = "Enter a valid email";
    if (strlen($pass) < 8)                          $errors[] = "Password must have 8+ characters";
    if (!$errors) {
        try {
            $stmt = $pdo->prepare("INSERT INTO users (name, email, password) VALUES (?, ?, ?)");
            $stmt->execute([$name, $email, password_hash($pass, PASSWORD_DEFAULT)]);
            header("Location: login.php?registered=1");
            exit;
        } catch (PDOException $ex) {
            $errors[] = "That email is already registered";
        }
    }
}
page_top("Create account");
foreach ($errors as $err) echo "<p class='err'>" . e($err) . "</p>";
?>
<form method="post">
  <label>Name <input name="name" required></label>
  <label>Email <input name="email" type="email" required></label>
  <label>Password <input name="password" type="password" required></label>
  <button>Register</button>
</form>
<p>Already registered? <a href="login.php">Log in</a></p>
<?php page_end(); ?>
