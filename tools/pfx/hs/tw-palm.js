// 쌍두천사 손바닥 강타 충격 (한 번): 바닥을 누르는 금빛 고리가 퍼지며 돌 부스러기가 튄다. 원점 = 가운데 (가로:세로 = 1:0.62)
import { TAU, cycle } from "../../core/index.js";
import { GOLD, MARB, OUT } from "./_holypal.js";
const D = 0.5, R = 60;
export const meta = { name: "HS twa palm", desc: "손바닥 강타", tags: ["hs"], size: [140, 96], origin: [70, 46], duration: D, loop: false, fps: 18, bg: "ground", options: {} };
export function draw(p, t) {
  const q = t / D, r = R * (0.7 + 0.6 * Math.sqrt(q)) / 1.3 * 1.3, a = 1 - q, w = Math.max(2, Math.round(8 * (1 - q)));
  for (let i = 0; i < 420; i++) { const g = i / 420 * TAU; for (let k = 0; k <= w; k++) { const rr = r - k; p.dot(Math.cos(g) * rr, Math.sin(g) * rr * 0.62, k === 0 ? OUT : k === 1 ? GOLD[5] : k < w ? GOLD[3] : GOLD[2], a); } }
  cycle(t, D, 16, 9, 0.4, (age, life, rr) => { const u = age / life, g = rr.range(0, TAU), d = r * rr.range(0.5, 1); p.dot(Math.cos(g) * d, Math.sin(g) * d * 0.62 - Math.sin(u * Math.PI) * 14, rr.chance(0.5) ? MARB[3] : MARB[4], 1 - u); });
}
