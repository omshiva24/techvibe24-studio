#!/usr/bin/env bash
# Runs the portal on PHP's built-in server and checks every step with curl.
set -e
cd "$(dirname "$0")"; rm -f portal.db jar.txt
php -S 127.0.0.1:8090 >/dev/null 2>&1 & PID=$!; trap "kill $PID; rm -f jar.txt" EXIT; sleep 1
U=http://127.0.0.1:8090; C="curl -s -b jar.txt -c jar.txt"
code() { curl -s -o /dev/null -w "%{http_code} %{redirect_url}" -b jar.txt -c jar.txt "$@"; }
echo "1. dashboard without login     -> $(code $U/dashboard.php)"
echo "2. register with bad data      -> $($C -d 'name=R&email=x&password=1' $U/register.php | grep -o "<p class='err'>[^<]*" | sed "s/<p class='err'>//" | paste -sd ';')"
echo "3. register Riya               -> $(code -d 'name=Riya Sharma&email=riya@example.com&password=Web@2026x' $U/register.php)"
echo "4. same email again            -> $($C -d 'name=Riya&email=riya@example.com&password=Web@2026x' $U/register.php | grep -o 'already registered')"
echo "5. wrong password              -> $($C -d 'email=riya@example.com&password=nope1234' $U/login.php | grep -o 'Wrong email or password')"
echo "6. correct login               -> $(code -d 'email=riya@example.com&password=Web@2026x' $U/login.php)"
TOKEN=$($C $U/dashboard.php | grep -o 'name="csrf" value="[0-9a-f]*' | head -1 | sed 's/.*value="//')
echo "7. CSRF token length           -> ${#TOKEN}"
for s in "21CS101&name=Riya Sharma&branch=CSE&cgpa=9.1" "21IT204&name=Arjun Nair&branch=IT&cgpa=8.4" "21CS117&name=Meera Iyer&branch=CSE&cgpa=9.6" "21EC309&name=<script>alert(1)</script>&branch=ECE&cgpa=7.8"; do
  code -d "csrf=$TOKEN&action=add&roll=$s" $U/dashboard.php >/dev/null; done
echo "8. rows after 4 adds           -> $($C $U/dashboard.php | grep -c '<td><form')"
echo "9. script tag escaped?         -> $($C $U/dashboard.php | grep -c '&lt;script&gt;alert(1)&lt;/script&gt;') escaped, $($C $U/dashboard.php | grep -c '<script>alert') raw"
echo "10. add without CSRF token     -> $(code -d 'action=add&roll=X&name=Hacker&branch=CSE&cgpa=1' $U/dashboard.php)"
ID=$(sqlite_id=$(php -r '$p=new PDO("sqlite:portal.db");echo $p->query("SELECT id FROM students WHERE roll=\"21EC309\"")->fetchColumn();'); echo $sqlite_id)
code -d "csrf=$TOKEN&action=delete&id=$ID" $U/dashboard.php >/dev/null
echo "11. rows after delete          -> $($C $U/dashboard.php | grep -c '<td><form')"
echo "12. top student (ORDER BY)     -> $($C $U/dashboard.php | grep -o '<td>[A-Z][a-z]* [A-Z][a-z]*</td>' | head -1 | sed 's/<[^>]*>//g')"
echo "13. logout then dashboard      -> $(code $U/logout.php) / $(code $U/dashboard.php)"
