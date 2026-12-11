<?php
// state.php - remember a user: a cookie (in the browser) and a session (on the server)
session_start();                                        // sends the PHPSESSID cookie
$_SESSION["visits"] = ($_SESSION["visits"] ?? 0) + 1;   // stored on the SERVER
if (isset($_GET["theme"])) {
    setcookie("theme", $_GET["theme"], [                // stored in the BROWSER
        "expires"  => time() + 7 * 24 * 60 * 60,        // 7 days = 604800 seconds
        "httponly" => true, "samesite" => "Lax"]);
}
$theme = $_COOKIE["theme"] ?? "(no cookie yet)";
echo "Visits in this session: {$_SESSION['visits']}\n";
echo "Theme cookie: $theme\n";
if (isset($_GET["logout"])) {
    session_destroy();                                  // forget the server data
    setcookie("theme", "", time() - 3600);              // a past date deletes a cookie
    echo "Logged out: session destroyed, cookie deleted\n";
}
