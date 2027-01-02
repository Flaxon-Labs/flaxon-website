// Honest check: questions that the answers were not written for. Run: node tests/ask_score.js
const fs = require('fs'), path = require('path');
const {createIndex, MAYBE} = require('../assets/js/ask-engine.js');
const search = createIndex(require(path.join(__dirname, '../data/ask/answers.json')));
const rows = fs.readFileSync(path.join(__dirname, 'ask_unseen.txt'), 'utf8').trim().split('\n').map(l => l.split('|'));
let direct = 0, suggested = 0;
for (const [question, pages] of rows) {
    const hit = matches => matches.some(m => pages.split(',').some(p => m.entry.url.includes(p)));
    const strong = search(question);
    if (hit(strong)) direct++;
    else if (!strong.length && hit(search(question, 3, MAYBE))) suggested++;
    else console.log('miss:', question);
}
console.log(`direct ${direct}, did-you-mean ${suggested}, missed ${rows.length - direct - suggested} of ${rows.length}`);
