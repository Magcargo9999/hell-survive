// 뿌리의 종복 자폭 (한 번): 꽃봉오리가 터지며 분홍 포자 구름과 꽃잎 조각이 튄다. 원점 = 바닥 가운데
import { TAU, cycle } from "../../core/index.js";
import { PINK, VINE, OUT } from "./_gardpal.js";
const D = 0.45, R = 46;
export const meta = { name: "HS grn bud burst", desc: "꽃봉오리 폭발", tags: ["hs"], size: [110, 90], origin: [55, 52], duration: D, loop: false, fps: 20, bg: "ground", options: {} };
export function draw(p, t) {
  const q = t / D, r = R * (0.3 + 0.7 * Math.sqrt(q)), a = 1 - q * q;
  const B = [[0, -6, 1], [-14, -2, 0.75], [13, -3, 0.8], [-6, -14, 0.7], [8, -13, 0.65]];
  for (const [bx, by, k] of B) { const rr = r * 0.42 * k; p.circle(bx * r / R, by * r / R, rr + 1, OUT, a); }
  for (const [bx, by, k] of B) { const rr = r * 0.42 * k; p.circle(bx * r / R, by * r / R, rr, q < 0.3 ? PINK[6] : PINK[4], a); p.circle(bx * r / R - rr * 0.3, by * r / R - rr * 0.3, rr * 0.55, q < 0.3 ? PINK[7] : PINK[5], a); }
  cycle(t, D, 14, 3, 0.4, (age, life, rr) => { const u = age / life, g = rr.range(0, TAU), d = 6 + u * rr.range(28, 50); p.dot(Math.cos(g) * d, Math.sin(g) * d * 0.7 - 8 - u * 6, rr.chance(0.3) ? VINE[3] : PINK[5], 1 - u); });
}
