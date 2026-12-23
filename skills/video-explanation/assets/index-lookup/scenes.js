// One coordinate system for this portrait lesson. Keep the data row fixed.
const rows = [67, 18, 31, 53, 12, 42];
const sorted = [...rows].sort((a, b) => a - b);
const mint = '#5BE8CB', gold = '#FFCC74', white = '#F4F7FF', dim = '#A6B8D6';
const col = i => (i - 2.5) * 132;

function text(ctx, value, x, y, size, color = white) {
  ctx.font = 'bold ' + size + 'px sans-serif';
  ctx.fillStyle = color;
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';
  ctx.fillText(value, x, y);
}

function tile(ctx, value, x, y, width = 116, highlight) {
  ctx.beginPath();
  ctx.roundRect(x - width / 2, y - 54, width, 108, 22);
  ctx.fillStyle = highlight || '#1B3153';
  ctx.fill();
  ctx.strokeStyle = highlight || '#425F89';
  ctx.lineWidth = 3;
  ctx.stroke();
  text(ctx, value, x, y + 2, 48, highlight ? '#0B152A' : white);
}

function path(ctx, x, y, endX, endY, progress) {
  const mid = (endY + y) / 2;
  ctx.beginPath();
  ctx.moveTo(x, y);
  ctx.bezierCurveTo(x, mid, endX, mid, endX, endY);
  ctx.lineWidth = 9;
  ctx.strokeStyle = '#425F89';
  ctx.stroke();
  ctx.save();
  ctx.strokeStyle = mint;
  const length = Math.abs(endX - x) + Math.abs(endY - y);
  ctx.setLineDash([progress * length, length]);
  ctx.stroke();
  ctx.restore();
}

function frame(s, step, title, draw) {
  const { left, top, w, h } = s.safe;
  const scale = Math.min(w / 880, h / 1100);
  const center = { x: left + w / 2, y: top + h / 2 };
  s.draw({ ...center, scale, at: 0, enter: 'none' }, ctx => {
    text(ctx, 'DATABASE INDEXES     /     0' + step, 0, -475, 34, mint);
    text(ctx, title, 0, -367, 66);
    draw(ctx);
  });
  // Keep the five chapter marks in the same position across cuts.
  s.draw({ ...center, scale, at: 0.3, dur: 0.6 }, (ctx, life) => {
    for (let i = 0; i < 5; i++) {
      const x = (i - 2) * 78 - 33;
      ctx.fillStyle = '#425F89';
      ctx.fillRect(x, -548, 66, 8);
      ctx.fillStyle = mint;
      if (i < step) ctx.fillRect(x, -548, 66 * (i === step - 1 ? life.p : 1), 8);
    }
  });
}

function table(ctx, active, color) {
  text(ctx, 'ORDERS', 0, 185, 34, dim);
  rows.forEach((id, i) => tile(ctx, id, col(i), 288, 116, i === active && color));
}

function tree(ctx, route, key) {
  for (const side of [-1, 1]) {
    const x = side * 211;
    path(ctx, 0, -161, x, -20, side > 0 ? route : 0);
    text(ctx, side < 0 ? 'Below 40' : '40 or more', side * 264, -135, 36, side > 0 && route ? mint : dim);
  }
  tile(ctx, 'Split at 40', 0, -215, 340);
  sorted.forEach((id, i) => tile(ctx, id, col(i) + (i < 3 ? -13 : 13), 35, 116,
    key && id === 42 ? mint : route && id >= 40 ? gold : null));
}

export default {
  search(s) {
    frame(s, 1, 'Where’s order 42?', ctx => {
      const p = s.p('#scan', 1.8, 'linear');
      text(ctx, '42', 0, -77, 218, gold);
      ctx.strokeStyle = mint;
      ctx.lineWidth = 10;
      ctx.beginPath();
      ctx.arc(0, -86, 178, -Math.PI / 2, -Math.PI / 2 + 2 * Math.PI * s.p(0, 1.25));
      ctx.stroke();
      table(ctx, Math.floor(4 * p), gold);
      text(ctx, 'Check every row?', 0, 464, 46, white);
    });
  },
  scan(s) {
    frame(s, 2, 'A table scan', ctx => {
      const p = s.p('#start', s.mark('hit') - s.mark('start'), 'linear');
      const i = Math.floor(p * (rows.length - 1));
      const color = p === 1 ? mint : gold;
      text(ctx, rows[i] + (p === 1 ? ' = 42' : ' ≠ 42'), 0, -130, 100, color);
      text(ctx, (i + 1) + ' of ' + rows.length + ' rows', 0, 12, 48, dim);
      table(ctx, i, color);
      const x = col(i);
      ctx.fillStyle = color;
      ctx.beginPath();
      ctx.moveTo(x, 372);
      ctx.lineTo(x - 22, 405);
      ctx.lineTo(x + 22, 405);
      ctx.fill();
      ctx.globalAlpha = s.p('Imagine', 0.5);
      text(ctx, 'Now try 1,000,000 rows', 0, 483, 44, gold);
    });
  },
  branch(s) {
    frame(s, 3, 'A separate index', ctx => {
      table(ctx);
      ctx.globalAlpha = s.p('#index', 0.5);
      tree(ctx, s.p('#right', 1.1), false);
      ctx.globalAlpha = s.p('#split', 0.5);
      text(ctx, '42 ≥ 40', 0, 464, 56, gold);
    });
  },
  lookup(s) {
    frame(s, 4, 'Follow the pointer', ctx => {
      const key = s.t >= s.mark('key');
      const found = s.t >= s.mark('found');
      tree(ctx, 1, key);
      path(ctx, col(sorted.indexOf(42)) + 13, 90, col(rows.indexOf(42)), 234,
        s.p('#follow', s.mark('found') - s.mark('follow')));
      table(ctx, found ? rows.indexOf(42) : -1, mint);
      text(ctx, found ? 'Order 42 found' : 'Which row?', 0, 464, 48, found ? mint : dim);
    });
  },
  cost(s) {
    frame(s, 5, 'What’s the cost?', ctx => {
      tile(ctx, 'New order 52', 0, -186, 436, gold);
      for (const [x, label, cue] of [[-200, 'Table', 'insert'], [200, 'Index', 'update']]) {
        const p = s.p('#' + cue, 0.8);
        path(ctx, 0, -132, x, 54, p);
        tile(ctx, p === 1 ? '+ 52' : '…', x, 108, 320, p === 1 && mint);
        text(ctx, label, x, 234, 52);
      }
      ctx.globalAlpha = s.p('#trade', 0.5);
      text(ctx, 'Extra work on insert', 0, 464, 46, gold);
    });
  },
};
