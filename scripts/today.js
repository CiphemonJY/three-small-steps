#!/usr/bin/env node
'use strict';
/*
 * Which three areas are up today, from a birthday and a date.
 *
 *   node scripts/today.js --dob 1990-05-20 [--tz America/Chicago] [--date 2027-01-04]
 *
 * Same birthday and same day, same three. Nothing to install, no network, nothing saved.
 */

const AREAS = [
  ['body', 'energy, movement, food'],
  ['people', 'friends, family, allies'],
  ['craft', 'making the thing itself'],
  ['voice', 'sharing, asking, selling'],
  ['results', 'numbers, money, finished work'],
  ['focus', 'rules, time, saying no'],
  ['learning', 'study, feedback, mentors'],
  ['rest', 'sleep, play, quiet'],
];

// The main stem inside each of the twelve branches.
const MAIN_STEM = [9, 5, 0, 1, 4, 2, 3, 5, 6, 7, 4, 8];
// The area for each of the ten ways a stem can relate to the birth day's stem.
const RELATION_AREA = [1, 2, 3, 4, 5, 5, 6, 6, 8, 7];
// The area for each of the 78 tarot cards: 22 majors, then wands, cups, swords, pentacles.
const CARD_AREA = [...'3381672517558616387445', ...'36422465157345', ...'22288866824422', ...'65882737117347', ...'56354253157316'].map(Number);

const mod = (a, m) => ((a % m) + m) % m;

function days(date, label) {
  const t = Date.parse(`${date}T00:00:00Z`);
  if (!/^\d{4}-\d{2}-\d{2}$/.test(date || '') || Number.isNaN(t) || new Date(t).toISOString().slice(0, 10) !== date) {
    throw new Error(`${label} must be a real date written YYYY-MM-DD`);
  }
  if (date < '1900' || date > '2101') throw new Error(`${label} must be between 1900 and 2100`);
  return t / 86400000 - 10957; // days since 2000-01-01
}

/** Three different areas, numbered 1 to 8. */
function pick(dob, date) {
  const birth = mod(days(dob, '--dob') + 54, 60);
  const n = days(date, '--date');
  const me = birth % 10;
  const area = (stem) => RELATION_AREA[2 * mod(Math.floor(stem / 2) - Math.floor(me / 2), 5) + mod(stem - me, 2)];
  const taken = [];
  for (let a of [
    area(mod(n + 4, 10)),
    area(MAIN_STEM[mod(n + 6, 12)]),
    CARD_AREA[mod(7 * birth + 29 * n, 78)],
  ]) {
    while (taken.includes(a)) a = (a % 8) + 1;
    taken.push(a);
  }
  return taken;
}

function today(tz) {
  try {
    const p = Object.fromEntries(new Intl.DateTimeFormat('en-US', { timeZone: tz, year: 'numeric', month: '2-digit', day: '2-digit' })
      .formatToParts(new Date()).map((x) => [x.type, x.value]));
    return `${p.year}-${p.month}-${p.day}`;
  } catch {
    throw new Error(`--tz must be a place such as America/Chicago, not ${tz}`);
  }
}

module.exports = { pick, AREAS, CARD_AREA };

if (require.main === module) {
  try {
    const o = {};
    const argv = process.argv.slice(2);
    for (let i = 0; i < argv.length; i += 2) {
      if (!['--dob', '--tz', '--date'].includes(argv[i])) throw new Error(`Unknown option ${argv[i]}. Use --dob YYYY-MM-DD, --tz ZONE, --date YYYY-MM-DD`);
      if (argv[i + 1] === undefined) throw new Error(`${argv[i]} needs a value`);
      o[argv[i].slice(2)] = argv[i + 1];
    }
    if (!o.dob) throw new Error('--dob YYYY-MM-DD is needed');
    const date = o.date || today(o.tz);
    if (o.dob > date) throw new Error('--dob is after the day being read');
    const areas = pick(o.dob, date).map((a) => ({ area: AREAS[a - 1][0], about: AREAS[a - 1][1] }));
    console.log(JSON.stringify({ date, areas }, null, 2));
  } catch (e) {
    console.error(JSON.stringify({ error: e.message }));
    process.exitCode = 1;
  }
}
