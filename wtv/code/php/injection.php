<?php
// injection.php - why prepared statements matter (run: php injection.php)
$pdo = new PDO("sqlite::memory:");
$pdo->exec("CREATE TABLE users (email TEXT, password TEXT)");
$pdo->exec("INSERT INTO users VALUES ('admin@site.com', 'secret')");

$email = "anything' OR '1'='1";          // what an attacker types in the email box
$pass  = "anything' OR '1'='1";

// UNSAFE: user input glued into the SQL string
$sql = "SELECT * FROM users WHERE email = '$email' AND password = '$pass'";
echo "Unsafe SQL : $sql\n";
echo "Rows found : " . count($pdo->query($sql)->fetchAll()) . "  -> attacker is logged in!\n\n";

// SAFE: placeholders; the input is sent as data, never as SQL code
$stmt = $pdo->prepare("SELECT * FROM users WHERE email = ? AND password = ?");
$stmt->execute([$email, $pass]);
echo "Prepared   : SELECT * FROM users WHERE email = ? AND password = ?\n";
echo "Rows found : " . count($stmt->fetchAll()) . "  -> attack blocked\n";
