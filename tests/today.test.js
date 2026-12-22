'use strict';
const test = require('node:test');
const assert = require('node:assert');
const path = require('node:path');
const { spawnSync } = require('node:child_process');
const { pick, CARD_AREA } = require('../scripts/today.js');

const run = (...args) => spawnSync(process.execPath, [path.join(__dirname, '../scripts/today.js'), ...args], { encoding: 'utf8' });

test('known picks, worked out by hand from the rule (made-up birthdays)', () => {
  for (const [dob, date, want] of [
    ['2000-01-01', '2027-01-01', [3, 1, 2]],
    ['1980-02-29', '2027-01-01', [8, 6, 7]],
    ['1995-05-05', '2027-02-14', [8, 6, 4]],
    ['1972-10-10', '2027-06-30', [6, 5, 2]],
    ['2008-08-08', '2027-12-31', [5, 1, 7]],
    ['1960-07-04', '2028-02-29', [4, 7, 2]],
  ]) assert.deepStrictEqual(pick(dob, date), want, `${dob} on ${date}`);
});

test('always three different areas, and all eight come up within a month', () => {
  assert.strictEqual(CARD_AREA.length, 78);
  for (let b = 0; b < 60; b += 1) {
    const dob = new Date(Date.UTC(1990, 0, 1 + b)).toISOString().slice(0, 10);
    let seen = [];
    for (let d = 0; d < 400; d += 1) {
      const three = pick(dob, new Date(Date.UTC(2027, 0, 1 + d)).toISOString().slice(0, 10));
      assert.strictEqual(new Set(three).size, 3);
      assert.ok(three.every((a) => a >= 1 && a <= 8));
      seen = [...seen, three].slice(-31);
      if (seen.length === 31) assert.strictEqual(new Set(seen.flat()).size, 8, `${dob} day ${d}`);
    }
  }
});

test('the command prints three areas, the same ones each time', () => {
  const a = run('--dob', '1990-05-20', '--date', '2027-01-04');
  assert.strictEqual(a.status, 0, a.stderr);
  assert.strictEqual(JSON.parse(a.stdout).areas.length, 3);
  assert.strictEqual(run('--dob', '1990-05-20', '--date', '2027-01-04').stdout, a.stdout);
  assert.strictEqual(run('--dob', '1990-05-20', '--tz', 'Asia/Tokyo').status, 0);
});

test('bad input says what to fix', () => {
  for (const args of [[], ['--dob', '1990-02-30'], ['--dob', '05/20/1990'], ['--dob', '1890-01-01'], ['--dob'], ['--dob', '2028-01-01', '--date', '2027-01-01'], ['--dob', '1990-05-20', '--tz', 'Nowhere/Here'], ['--name', 'x']]) {
    const r = run(...args);
    assert.strictEqual(r.status, 1, args.join(' '));
    assert.ok(JSON.parse(r.stderr).error, args.join(' '));
  }
});
