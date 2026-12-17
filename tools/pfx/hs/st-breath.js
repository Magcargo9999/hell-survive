// 흑철 브레스 덩이 (반복): 검은 쇳가루 연기 뭉치 속에서 쇳물 불꽃이 일렁이고, 쇳조각 불티가 튄다. +x 방향으로 뿜어진다. 원점 = 가운데
import { TAU, cycle } from "../../core/index.js";
import { IRON, MOLT, OUT } from "./_ironpal.js";
const D = 0.5;
export const meta = { name: "HS steel breath", desc: "흑철 브레스", tags: ["hs"], size: [48, 40], origin: [24, 20], duration: D, loop: true, fps: 16, bg: "ground", options: {} };
export function draw(p, t) {
  const ph = t / D;
  const B = [[0, 0, 11], [-8, 4, 8], [7, 5, 8], [-4, -7, 8], [8, -5, 7]];
  for (const [dx, dy, r] of B) { const w = r * (1 + 0.08 * Math.sin(ph * TAU + dx)); p.circle(dx, dy, w + 1, OUT); }
  for (const [dx, dy, r] of B) { const w = r * (1 + 0.08 * Math.sin(ph * TAU + dx)); p.circle(dx, dy, w, IRON[2]); p.circle(dx - 2, dy - 2, w * 0.7, IRON[3]); }
  for (let i = 0; i < 3; i++) {   // 안에서 일렁이는 쇳물 불꽃
    const a = ph * TAU + i * 2.1, x = Math.cos(a) * 4, y = Math.sin(a * 1.3) * 3;
    p.circle(x, y, 4.5, MOLT[3]); p.circle(x, y, 3, MOLT[5]); p.circle(x + 0.5, y - 0.5, 1.6, MOLT[7]);
  }
  cycle(t, D, 8, 4, 0.35, (age, life, r) => { const q = age / life, a = r.range(-0.7, 0.7); p.px(Math.cos(a) * (10 + q * 16), Math.sin(a) * (8 + q * 12), q < 0.5 ? MOLT[6] : MOLT[4]); });
}
