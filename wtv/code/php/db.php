<?php
// db.php - one PDO connection for the whole app (SQLite file; MySQL needs only a new DSN)
// MySQL: new PDO("mysql:host=localhost;dbname=portal;charset=utf8mb4", "root", "password");
session_start();
$pdo = new PDO("sqlite:" . __DIR__ . "/portal.db");
$pdo->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);
$pdo->setAttribute(PDO::ATTR_DEFAULT_FETCH_MODE, PDO::FETCH_ASSOC);

$pdo->exec("CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL, email TEXT UNIQUE NOT NULL, password TEXT NOT NULL)");
$pdo->exec("CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    roll TEXT NOT NULL, name TEXT NOT NULL, branch TEXT NOT NULL, cgpa REAL NOT NULL)");

function e($s) { return htmlspecialchars($s, ENT_QUOTES, "UTF-8"); }   // escape output: stops XSS

function csrf_token() {
    if (empty($_SESSION["csrf"])) $_SESSION["csrf"] = bin2hex(random_bytes(16));
    return $_SESSION["csrf"];
}
function check_csrf() {
    if (!hash_equals($_SESSION["csrf"] ?? "", $_POST["csrf"] ?? "")) { http_response_code(403); exit("Bad CSRF token"); }
}

function page_top($title) {
    echo "<!DOCTYPE html><html lang='en'><head><meta charset='UTF-8'><title>" . e($title) . "</title>
          <link rel='stylesheet' href='style.css'></head><body><main class='box'><h1>" . e($title) . "</h1>";
}
function page_end() { echo "</main></body></html>"; }
