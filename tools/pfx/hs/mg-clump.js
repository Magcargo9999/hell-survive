// 방출 고리 한 덩이 (반복, 고리를 따라 이어 붙인다): 산호 포자 덩이가 부글거리고 가장자리에 밝은 테가 돈다
import { TAU, WHITE, cycle } from "../../core/index.js";
import { L, R } from "./_mgpal.js";
const D = 0.5;
export const meta = { name: "HS mgn clump", desc: "만균 방출 포자 덩이", tags: ["hs"], size: [26, 26], origin: [13, 13], duration: D, loop: true, fps: 16, bg: "ground", options: {} };
export function draw(p, t) {
  const ph = (t / D) * TAU;
  p.glow(0, 0, 11, R[4], 0.45);
  for (let i = 0; i < 5; i++) { const a = (i / 5) * TAU + ph * 0.3, r = 4 + Math.sin(ph + i * 2) * 1.2, x = Math.cos(a) * r, y = Math.sin(a) * r * 0.8;
    p.circle(x, y, 3.2, R[2]); p.circle(x - 0.4, y - 0.4, 2.3, R[4]); p.px(x - 1, y - 1, R[6]); }
  p.circle(0, 0, 3, R[5]); p.px(-1, -1, WHITE);
  cycle(t, D, 5, 4, 0.35, (age, life, r) => { const q = age / life, a = r.range(0, TAU); p.dot(Math.cos(a) * (6 + q * 5), Math.sin(a) * (5 + q * 4) - q * 4, r.chance(0.5) ? L[5] : R[5], 1 - q); });
}
