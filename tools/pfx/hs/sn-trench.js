// 불구렁이 용암 참호 (반복 · 이어 붙이는 타일): 그을린 바닥 → 현무암 덩이 테두리 → 흐르는 용암(떠다니는 식은 껍질 · 터지는 기포 · 튀는 불티).
// 가로 32px 주기로 이어진다 — 게임이 선분을 따라 돌려 늘어놓는다. 원점 = 왼쪽 끝 · 가운데 줄. opts.cool = 식어 가는 참호
import { TAU, Rng, cycle } from "../../core/index.js";
import { ROCK, LAVA, OUT, rock } from "./_lavapal.js";
const D = 1.2, T = 32;
export const meta = { name: "HS snake trench", desc: "불구렁이 용암 참호", tags: ["hs"], size: [T, 40], origin: [0, 20], duration: D, loop: true, fps: 10, bg: "ground", options: { cool: false } };
const S = (x, k, ph = 0) => Math.sin(TAU * k * x / T + ph);
const hsh = (x, y) => { const v = Math.sin(x * 12.9898 + y * 78.233) * 43758.5453; return v - Math.floor(v); };
export function draw(p, t, o = {}) {
  const cool = !!(o.cool || (o.options && o.options.cool)), ph = t / D;
  for (let x = 0; x < T; x++) {
    const w = 10.5 + 1.5 * S(x, 1) + 1.1 * S(x, 2, 1.3) + 0.6 * S(x, 3, 0.4);
    for (let y = -Math.ceil(w) - 3; y <= Math.ceil(w) + 3; y++) {
      const d = Math.abs(y) - w;
      if (d > 2.6) continue;
      if (d > 0.6) { if (hsh(x, y) < 0.75) p.dot(x, y, ROCK[1], 0.75); continue; }   // 그을린 바닥
      if (d > -0.6) { p.px(x, y, OUT); continue; }
      if (d > -3.2) {   // 현무암 테두리 (안쪽 가장자리는 용암에 달궈진다)
        const h = hsh(x * 0.5 | 0, y * 0.5 | 0), c = d < -2.4 ? (cool ? ROCK[4] : LAVA[1]) : h > 0.7 ? ROCK[4] : h > 0.35 ? ROCK[3] : ROCK[2];
        p.px(x, y, y < 0 && d > -1.6 && h > 0.5 ? ROCK[5] : c); continue;
      }
      const e = Math.abs(y) / Math.max(1, w - 3.2);
      const n = 0.6 * S(x, 2, -TAU * ph) * Math.cos(y * 0.42 + 0.8) + 0.45 * S(x, 3, -TAU * ph * 2 + 2.1) * Math.cos(y * 0.6 - 1.1) + 0.25 * S(x, 5, -TAU * ph * 3 + y * 0.3);   // 떠내려가는 껍질
      const th = cool ? 0.0 : 0.42;
      let c;
      if (n > th + 0.18) c = cool ? ROCK[2] : ROCK[3];
      else if (n > th) c = cool ? LAVA[1] : LAVA[2];
      else if (cool) c = e < 0.35 ? LAVA[3] : e < 0.7 ? LAVA[2] : LAVA[1];
      else c = e < 0.18 ? LAVA[7] : e < 0.4 ? LAVA[6] : e < 0.65 ? LAVA[5] : e < 0.85 ? LAVA[4] : LAVA[3];
      if (!cool && c === LAVA[6] && S(x, 2, -TAU * ph * 2 + y) > 0.85) c = LAVA[7];   // 흐르는 하얀 줄기
      p.px(x, y, c);
    }
  }
  for (const [bx, k] of [[5, 0], [17, 1], [27, 2]]) {   // 기포: 부풀다 터진다
    const q = ((ph * 2 + k * 0.37) % 1), by = [-3, 2, -1][k];
    if (cool && k !== 1) continue;
    if (q < 0.7) { const r = 0.8 + q * 2.6; p.circle(bx, by, r, cool ? LAVA[3] : LAVA[5]); p.dot(bx - r * 0.4, by - r * 0.4, LAVA[7]); }
    else { const u = (q - 0.7) / 0.3; p.ring(bx, by, 2 + u * 3, 1, LAVA[6], 1 - u); for (let i = 0; i < 4; i++) { const a = i * 1.57 + 0.6; p.dot(bx + Math.cos(a) * (2 + u * 6), by + Math.sin(a) * (2 + u * 6) - u * 4, LAVA[7], 1 - u); } }
  }
  for (const [rx, ry, r] of [[3, -12, 1.8], [11, 11, 1.4], [21, -11, 1.2], [29, 12, 1.7]]) rock(p, rx, ry, r, 1, cool ? 0 : 1);   // 테두리 돌덩이
  if (!cool) cycle(t, D, 6, 11, 0.6, (age, life, r) => { const q = age / life, x = r.range(2, T - 2); p.dot(x + Math.sin(q * 9 + x) * 1.5, -q * r.range(10, 20) + r.range(-4, 4), q < 0.4 ? LAVA[7] : LAVA[5], 1 - q); });   // 불티
}
