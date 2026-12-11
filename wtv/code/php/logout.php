<?php
require "db.php";
$_SESSION = [];
session_destroy();                       // remove the session data on the server
setcookie(session_name(), "", time() - 3600, "/");   // and expire the cookie in the browser
header("Location: login.php");
