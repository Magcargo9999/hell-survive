// 영원의 온실주 의식의 꽃 원 (반복): 바닥에 피어난 거대한 꽃 — 여덟 장 꽃잎(테두리 · 잎맥)이 천천히 돌고, 가운데 금빛 꽃술에서 꽃가루가 피어오른다. 원점 = 가운데 (가로:세로 = 1.1:1)
import { TAU, cycle } from "../../core/index.js";
import { PINK, GOLD, OUT } from "./_gardpal.js";
const D = 2.0, R = 100, YS = 1 / 1.1;
export const meta = { name: "HS grn flower ring", desc: "의식의 꽃 원", tags: ["hs"], size: [216, 196], origin: [108, 98], duration: D, loop: true, fps: 10, bg: "ground", options: {} };
export function draw(p, t) {
  const rot = (t / D) * TAU / 8;   // 한 바퀴의 1/8 = 꽃잎 하나 (이음매 없이 돈다)
  for (let y = -R; y <= R; y++) for (let x = -R; x <= R; x++) {
    const yy = y / YS, d = Math.hypot(x, yy); if (d > R) continue;
    const a = Math.atan2(yy, x) - rot, m = ((a % (TAU / 8)) + TAU / 8) % (TAU / 8) / (TAU / 8) - 0.5;   // 꽃잎 안 위치 (-0.5..0.5)
    const pr = R * (0.92 - 0.55 * m * m * 4), ir = R * 0.16;
    if (d > pr + 1.5) { if (d > R - 2) p.px(x, y, PINK[1]); else if (((x + y) & 3) === 0) p.px(x, y, PINK[1]); continue; }
    if (d > pr) { p.px(x, y, OUT); continue; }
    if (d < ir) { p.px(x, y, d < ir - 2 ? (((x * 3 + y * 7) & 7) === 0 ? GOLD[4] : GOLD[3]) : GOLD[1]); continue; }
    const u = (d - ir) / (pr - ir), vein = Math.abs(m) < 0.035;
    p.px(x, y, Math.abs(m) > 0.46 ? PINK[2] : vein ? PINK[3] : u > 0.82 ? PINK[6] : u > 0.55 ? PINK[5] : u > 0.25 ? PINK[4] : PINK[3]);
  }
  cycle(t, D, 18, 8, 1.0, (age, life, r) => { const q = age / life, a = r.range(0, TAU), d = r.range(4, 18) + q * r.range(30, 70); p.px(Math.cos(a) * d, Math.sin(a) * d * YS - q * 22, q < 0.4 ? GOLD[4] : GOLD[3]); });
}
