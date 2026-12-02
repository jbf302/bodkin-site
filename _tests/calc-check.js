// Run: node _tests/calc-check.js   (Jekyll skips folders starting with _ that aren't collections)
const assert = require('assert');
const c = require('../assets/js/calc.js');

// Worked example from the app: 1000 tent on 13 mesh in 3 strands of crewel.
let r = c.thread({ craft: 'needlepoint', mesh: 13, thread: 'crewel', stitch: 'tent', stitches: 1000 });
assert.deepStrictEqual([r.yards, r.strands, r.skeins], [10, 3, 2]);
// Cross-stitch: 500 crosses on 14 count, 2 strands floss: 500*2*0.5/80*1.15 = 7.19 -> 7.5 yd -> ceil(15/52.2) = 1.
r = c.thread({ craft: 'cross', mesh: 14, thread: 'floss', stitch: 'cross', stitches: 500 });
assert.deepStrictEqual([r.yards, r.strands, r.skeins], [7.5, 2, 1]);
// Persian wool is 3-ply: an 8 yd card holds 24 yd of single plies. 1000 tent on 13 mesh at 2 strands -> 10 yd -> ceil(20/24) = 1 card.
r = c.thread({ craft: 'needlepoint', mesh: 13, thread: 'persian', stitch: 'tent', stitches: 1000 });
assert.deepStrictEqual([r.yards, r.strands, r.skeins], [10, 2, 1]);
// Typed strands override the default.
assert.strictEqual(c.thread({ craft: 'needlepoint', mesh: 13, thread: 'crewel', stitch: 'tent', stitches: 1000, strands: 2 }).strands, 2);
assert.strictEqual(c.thread({ craft: 'needlepoint', mesh: 13, thread: 'crewel', stitch: 'tent', stitches: 0 }).skeins, 0);

let s = c.size({ craft: 'cross', mesh: 14, across: 112, down: 84 });
assert.deepStrictEqual([s.width, s.height, s.cutWidth, s.cutHeight, s.needle], [8, 6, 12, 10, 24]);
assert.match(s.frame, /10 in embroidery hoop/);
s = c.size({ craft: 'needlepoint', mesh: 13, across: 90, down: 90 });
assert.deepStrictEqual([s.cutWidth, s.needle], [11, 20]);
assert.match(s.frame, /two 11 in and two 11 in/);
assert.match(c.size({ craft: 'cross', mesh: 11, across: 200, down: 100 }).frame, /Q-Snap/);
assert.deepStrictEqual(['tapestry', 'crewel', 'pearl5', 'floss'],
  [c.recommendedThread('needlepoint', 12), c.recommendedThread('needlepoint', 18), c.recommendedThread('needlepoint', 24), c.recommendedThread('cross', 14)]);
console.log('calc ok');
