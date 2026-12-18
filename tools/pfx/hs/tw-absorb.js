// 쌍두천사 성흔 흡수 (한 번): 같은 색 파동을 받아들이는 고리 — 금빛(기본) 또는 핏빛(opts.red)으로 퍼지며 안으로 빛 조각이 빨려 든다. 원점 = 가운데
import { TAU, cycle } from "../../core/index.js";
import { GOLD, CRIM, OUT } from "./_holypal.js";
const D = 0.4;
export const meta = { name: "HS twa absorb", desc: "성흔 흡수", tags: ["hs"], size: [70, 70], origin: [35, 35], duration: D, loop: false, fps: 20, bg: "ground", options: { red: false } };
export function draw(p, t, o = {}) {
  const red = !!(o.red || (o.options && o.options.red)), K = red ? CRIM : GOLD, q = t / D, r = 10 + 15 * q, a = 1 - q;
  for (let i = 0; i < 160; i++) { const g = i / 160 * TAU; p.dot(Math.cos(g) * (r + 1), Math.sin(g) * (r + 1), OUT, a); p.dot(Math.cos(g) * r, Math.sin(g) * r, K[4], a); p.dot(Math.cos(g) * (r - 1), Math.sin(g) * (r - 1), K[3], a); }
  cycle(t, D, 10, 3, 0.3, (age, life, rr) => { const u = age / life, g = rr.range(0, TAU), d = 28 * (1 - u); p.dot(Math.cos(g) * d, Math.sin(g) * d, K[5], a); });
}
