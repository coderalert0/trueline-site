// Tests for the free web demo's tracer (stencil-demo.js), on pictures drawn here. Run: node src/tests/demo_test.js
const assert = require('node:assert/strict');
const core = require('../../stencil-demo.js');

function canvas(w, h, fill) { const g = new Float32Array(w * h).fill(255); fill(g, w, h); return g; }
const count = (ink, test) => { let n = 0; for (let i = 0; i < ink.length; i++) if (ink[i] && test(i)) n++; return n; };

// A black square on white paper: the outline follows its border, the middle and the far paper stay clean.
{
  const w = 200, h = 200;
  const g = canvas(w, h, (g) => { for (let y = 60; y < 140; y++) for (let x = 60; x < 140; x++) g[y * w + x] = 0; });
  const ink = core.trace(g, w, h, 'photo', 0.5);
  const at = (x, y) => ink[y * w + x];
  const border = count(ink, (i) => { const x = i % w, y = (i / w) | 0; return Math.abs(x - 60) <= 4 || Math.abs(x - 139) <= 4 || Math.abs(y - 60) <= 4 || Math.abs(y - 139) <= 4; });
  assert.ok(border > 250, `lines along the square's border (${border})`);
  assert.equal(at(100, 100), 0, 'the middle of the square stays paper (an outline, not a fill)');
  assert.equal(at(10, 10), 0, 'empty paper stays paper');
  assert.equal(count(ink, (i) => { const x = i % w, y = (i / w) | 0; return x < 40 || y < 40 || x > 160 || y > 160; }), 0, 'no specks far from the square');
}

// Blank paper gives a blank stencil.
{
  const w = 120, h = 80;
  const ink = core.trace(canvas(w, h, () => {}), w, h, 'photo', 1);
  assert.equal(count(ink, () => true), 0);
}

// A drawing photographed in uneven light (bright left, grey right): line art keeps the pen stroke and not the shadow.
{
  const w = 300, h = 150;
  const g = canvas(w, h, (g) => {
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) g[y * w + x] = 250 - 90 * (x / w);   // the light falls off
    for (let y = 20; y < 130; y++) for (let x = 148; x < 152; x++) g[y * w + x] = 40;          // a pen line
  });
  const ink = core.trace(g, w, h, 'drawing', 0.5);
  assert.ok(count(ink, (i) => { const x = i % w; return x >= 146 && x <= 153; }) > 300, 'the pen line');
  assert.equal(count(ink, (i) => { const x = i % w; return x < 120 || x > 180; }), 0, 'no ink from the shadow');
}

// More detail keeps more lines on a busy picture.
{
  const w = 160, h = 160;
  const g = canvas(w, h, (g) => { for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) g[y * w + x] = 128 + 100 * Math.sin(x / 3) * Math.sin(y / 5); });
  const lo = count(core.trace(g, w, h, 'photo', 0), () => true), hi = count(core.trace(g, w, h, 'photo', 1), () => true);
  assert.ok(hi > lo, `detail 1 (${hi}) keeps more than detail 0 (${lo})`);
}

// Pictures are traced at up to 900 pixels on the long side (the app works at full size).
assert.deepEqual(core.fitted(4000, 3000, core.MAX_SIDE), { w: 900, h: 675 });
assert.deepEqual(core.fitted(600, 400, core.MAX_SIDE), { w: 600, h: 400 });

// See-through pixels count as white paper.
assert.equal(core.toGray(new Uint8ClampedArray([0, 0, 0, 0]), 1, 1)[0], 255);

console.log('demo tracer: all tests passed');
