#!/usr/bin/env bash
# Integration test against a running Tomcat: bash test_web.sh http://localhost:8080/portal
B=${1:-http://localhost:8080/portal}; J=$(mktemp); C="curl -s -b $J -c $J"
pass=0; fail=0
check() { if echo "$2" | grep -q -- "$3"; then echo "PASS $1"; pass=$((pass+1)); else echo "FAIL $1 (wanted: $3)"; echo "$2" | head -5; fail=$((fail+1)); fi; }
check "servlet reads ?name"        "$($C "$B/hello?name=Riya")"                     "Hello, Riya!"
check "same object, 2nd request"   "$($C "$B/hello?name=Riya")"                     "Request number 2"
check "output is escaped"          "$($C "$B/hello?name=%3Cb%3Ex%3C/b%3E")"         "&lt;b&gt;x&lt;/b&gt;"
for s in "roll=21CS101&name=Riya Sharma&branch=CSE&cgpa=9.1" "roll=21IT204&name=Arjun Nair&branch=IT&cgpa=8.4" "roll=21CS117&name=Meera Iyer&branch=CSE&cgpa=9.6"; do
  check "POST register -> 302"     "$(curl -s -o /dev/null -w '%{http_code} %{redirect_url}' -b $J -c $J -d "$s" "$B/register")" "302 .*/portal/students"
done
check "bad CGPA -> forward + msg"  "$($C -d 'roll=X1&name=Test User&branch=IT&cgpa=abc' "$B/register")" "CGPA must be a number"
check "duplicate roll"             "$($C -d 'roll=21CS101&name=Someone&branch=IT&cgpa=7' "$B/register")" "Roll number already exists"
PAGE="$($C "$B/students")"
check "JSP lists 3 students"       "$(echo "$PAGE" | grep -c '<td>21')"            "^3$"
check "ORDER BY cgpa DESC"         "$(echo "$PAGE" | grep -o '<td>21[A-Z0-9]*</td>' | head -1)" "21CS117"
check "session attribute in JSP"   "$PAGE"                                          "Last added in your session: Meera Iyer"
$C "$B/visits" >/dev/null
check "HttpSession counter"        "$($C "$B/visits")"                              "Visits in this session: 2"
check "cookie written"             "$(curl -s -D - -o /dev/null "$B/visits?theme=dark")" "theme=dark; Max-Age=604800"
JSP="$($C "$B/jspdemo.jsp?city=Puducherry")"
check "JSP expression"             "$JSP"                                           "today is 2026-12-11"
check "JSP declaration method"     "$JSP"                                           "grade(86) = A+"
check "jsp:useBean / getProperty"  "$JSP"                                           "Riya Sharma, cgpa"
check "EL reads a parameter"       "$JSP"                                           "Puducherry"
check "custom 404 page"            "$(curl -s -w ' status=%{http_code}' "$B/nope" | tr -d '\n')"  "page not found.*status=404"
echo "--- students page HTML ---"; echo "$PAGE"
echo "--- jspdemo HTML ---"; echo "$JSP"
echo "RESULT: $pass passed, $fail failed"; rm -f $J; [ $fail -eq 0 ]
