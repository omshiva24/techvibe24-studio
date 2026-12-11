<?php
require "db.php";
$error = "";
if ($_SERVER["REQUEST_METHOD"] === "POST") {
    $stmt = $pdo->prepare("SELECT * FROM users WHERE email = ?");       // prepared statement
    $stmt->execute([trim($_POST["email"] ?? "")]);
    $user = $stmt->fetch();
    if ($user && password_verify($_POST["password"] ?? "", $user["password"])) {
        session_regenerate_id(true);                // new session id after login
        $_SESSION["user"] = $user["name"];
        header("Location: dashboard.php");
        exit;
    }
    $error = "Wrong email or password";
}
page_top("Log in");
if (isset($_GET["registered"])) echo "<p class='ok'>Account created. Please log in.</p>";
if ($error) echo "<p class='err'>" . e($error) . "</p>";
?>
<form method="post">
  <label>Email <input name="email" type="email" required></label>
  <label>Password <input name="password" type="password" required></label>
  <button>Log in</button>
</form>
<p>New here? <a href="register.php">Create an account</a></p>
<?php page_end(); ?>
