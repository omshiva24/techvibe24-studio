// Tests for seating.js: 8,000 random exams.   Run with:  node tests/seating.test.js
// © 2026 P Om Shiva. All rights reserved.
const fs = require('fs');
const path = require('path');
const vm = require('vm');

const box = {};
vm.createContext(box);
vm.runInContext(fs.readFileSync(path.join(__dirname, '..', 'seating.js'), 'utf8'), box);
const { makeRolls, planSeating, findSeat } = box;

let fails = 0;
const check = (ok, what) => {
  if (!ok && fails++ < 10) console.log('FAIL:', what);
};

// 1. roll numbers keep their zeros and skip absentees
const rolls = makeRolls({ prefix: '23CS', from: '001', to: '012', skip: '007, 23cs010 11' });
check(rolls.join(' ') === '23CS001 23CS002 23CS003 23CS004 23CS005 23CS006 23CS008 23CS009 23CS012', 'makeRolls');

// 2. random exams
let seed = 7;
const random = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
const pick = n => 1 + Math.floor(random() * n);
let exams = 0;
for (let t = 0; t < 4000; t++) {
  const branches = Array.from({ length: pick(5) }, (_, i) => ({
    name: 'B' + i, prefix: 'P' + i + '-', from: '1', to: String(pick(80)), skip: random() < 0.3 ? '2 5' : ''
  }));
  const halls = Array.from({ length: pick(4) }, (_, i) => ({ name: 'H' + i, rows: pick(9), benches: pick(5), perBench: pick(3) }));
  for (const strict of [true, false]) {
    exams++;
    const plan = planSeating(branches, halls, strict);
    const seen = new Set();
    let breaks = 0;
    for (const hall of plan.halls) {
      if (!hall.grid) continue;
      hall.grid.forEach((row, r) =>
        row.forEach((cell, s) => {
          if (!cell || !cell.roll) return;
          check(!seen.has(cell.roll), 'a student seated twice');
          seen.add(cell.roll);
          const left = s > 0 ? row[s - 1] : null;
          const front = r > 0 ? hall.grid[r - 1][s] : null;
          if ((left && left.roll && left.b === cell.b) || (front && front.roll && front.b === cell.b)) breaks++;
        })
      );
    }
    check(seen.size === plan.seated, 'seated count');
    check(plan.seated + plan.notSeated === plan.total, 'numbers add up');
    check(breaks === plan.ruleBreaks, 'rule breaks counted');
    if (strict) check(breaks === 0, 'strict mode never seats one branch together');
    const first = [...seen][0];
    if (first) check(findSeat(plan, first.toLowerCase()) !== null, 'findSeat');
  }
}
console.log(`${exams} exams tested, ${fails} failures`);
process.exit(fails ? 1 : 0);
