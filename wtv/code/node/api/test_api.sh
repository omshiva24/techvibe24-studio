#!/usr/bin/env bash
# Integration test for the REST API (needs MongoDB + `npm start` running on :3000)
B=${1:-http://localhost:3000}; pass=0; fail=0
check() { if echo "$2" | grep -q -- "$3"; then echo "PASS $1"; pass=$((pass+1)); else echo "FAIL $1 (wanted: $3) got: $2"; fail=$((fail+1)); fi; }
J='-H Content-Type:application/json'
R1=$(curl -s -w ' %{http_code}' $J -d '{"name":"Riya Sharma","branch":"CSE","cgpa":9.1}' $B/api/students)
check "POST create -> 201"        "$R1" '"name":"Riya Sharma".* 201$'
ID=$(echo "$R1" | grep -o '"_id":"[0-9a-f]*"' | cut -d'"' -f4)
curl -s $J -d '{"name":"Arjun Nair","branch":"IT","cgpa":8.4}' $B/api/students >/dev/null
curl -s $J -d '{"name":"Meera Iyer","branch":"CSE","cgpa":9.6}' $B/api/students >/dev/null
check "POST invalid -> 400"       "$(curl -s -w ' %{http_code}' $J -d '{"name":"X","branch":"MECH","cgpa":12}' $B/api/students)" 'name needs 3+ characters.*branch must be.*cgpa must be 0-10.* 400$'
check "GET list (3 docs)"         "$(curl -s $B/api/students | grep -o '"_id"' | wc -l)" '^3$'
check "GET ?branch=CSE&sort=cgpa" "$(curl -s "$B/api/students?branch=CSE&sort=cgpa")" '^\[{"_id":"[0-9a-f]*","name":"Meera Iyer"'
check "GET one by id"             "$(curl -s $B/api/students/$ID)" '"name":"Riya Sharma"'
check "GET bad id -> 400"         "$(curl -s -w ' %{http_code}' $B/api/students/123)" 'bad id.* 400$'
check "PUT update"                "$(curl -s -X PUT $J -d '{"name":"Riya Sharma","branch":"CSE","cgpa":9.3}' $B/api/students/$ID)" '"updated":1'
check "updated value"             "$(curl -s $B/api/students/$ID)" '"cgpa":9.3'
check "DELETE -> 204"             "$(curl -s -o /dev/null -w '%{http_code}' -X DELETE $B/api/students/$ID)" '^204$'
check "GET deleted -> 404"        "$(curl -s -w ' %{http_code}' $B/api/students/$ID)" 'not found.* 404$'
check "unknown route -> 404"      "$(curl -s -w ' %{http_code}' $B/api/nothing/here)" 'no such route.* 404$'
check "static front-end served"   "$(curl -s $B/)" '<h1>Students</h1>'
echo "RESULT: $pass passed, $fail failed"; [ $fail -eq 0 ]
