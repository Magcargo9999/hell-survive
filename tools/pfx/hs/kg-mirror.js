// 심해의 물거울 (반복): 일렁이는 물방울 구슬 — 안쪽에 하늘빛이 비쳐 돌고, 테두리 물결이 흔들리며, 하얀 반사광이 미끄러진다. 원점 = 가운데
import { TAU } from "../../core/index.js";
import { SEA, FOAM, OUT } from "./_seapal.js";
const D = 1.0, R = 18;
export const meta = { name: "HS kg mirror", desc: "심해의 물거울", tags: ["hs"], size: [46, 46], origin: [23, 23], duration: D, loop: true, fps: 12, bg: "ground", options: {} };
export function draw(p, t) {
  const ph = t / D;
  for (let y = -R - 2; y <= R + 2; y++) for (let x = -R - 2; x <= R + 2; x++) {
    const a = Math.atan2(y, x), rr = R * (1 + 0.06 * Math.sin(a * 3 + ph * TAU) + 0.04 * Math.sin(a * 5 - ph * TAU * 2)), d = Math.hypot(x, y); if (d > rr + 1) continue;
    if (d > rr) { p.px(x, y, OUT); continue; }
    const e = d / rr, sw = Math.sin(a * 2 + ph * TAU + e * 5);
    p.px(x, y, e > 0.86 ? (y < 0 ? SEA[6] : SEA[4]) : e > 0.6 ? (sw > 0.4 ? SEA[5] : SEA[3]) : sw > 0.2 ? SEA[5] : y < -2 ? SEA[6] : SEA[4]);
  }
  const ha = ph * TAU, hx = -6 + Math.cos(ha) * 2, hy = -7 + Math.sin(ha) * 1.5;   // 미끄러지는 반사광
  p.ellipse(hx, hy, 4, 2.4, FOAM); p.px(hx + 4, hy + 2, SEA[7]); p.px(8, 9, SEA[7]); p.px(9, 8, FOAM);
}
