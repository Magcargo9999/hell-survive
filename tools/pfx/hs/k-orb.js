// hell survive v10.88 지옥불 구슬 (스킬 카드): 붉은 불덩이 — 둘레로 작은 불 혀가 일렁이고 불씨가 튄다 (반복)
import { PAL, fit, cycle, TAU, WHITE, sparkle } from "../../core/index.js";
const D = 0.6;
export const meta = { name: "HS hell orb", desc: "지옥불 구슬", tags: ["hs"], size: [40, 44], origin: [20, 24], duration: D, loop: true, fps: 15, bg: "ground", options: { palette: PAL.fire } };
export function draw(p, t, o) {
  const C = fit(o.palette, 8), ph = (t / D) * TAU;
  p.glow(0, 0, 14, C[4], 0.55);
  for (let k = 0; k < 7; k++) {   // 불 혀
    const g = (k / 7) * TAU + Math.sin(ph + k) * 0.25, L = 3 + 2.5 * (0.5 + 0.5 * Math.sin(ph * 2 + k * 1.7));
    const bx = Math.cos(g) * 6, by = Math.sin(g) * 6;
    p.line(bx, by, bx + Math.cos(g) * L * 0.6, by + Math.sin(g) * L * 0.6 - L * 0.8, C[5]);
  }
  p.circle(0, 0, 7, C[3]); p.circle(0, 0, 5.6, C[4]); p.circle(-0.6, -0.6, 4, C[5]); p.circle(-1.2, -1.4, 2.4, C[6]); p.px(-2, -2, WHITE);
  cycle(t, D, 6, 1, 0.4, (age, life, r) => { const q = age / life, a = r.range(0, TAU); p.dot(Math.cos(a) * (6 + q * 6), Math.sin(a) * 5 - q * 10, r.chance(0.5) ? C[6] : C[5], 1 - q); });
  sparkle(p, -2, -3, 1.5 + Math.sin(ph * 3), WHITE, C[6], 0.5);
}
