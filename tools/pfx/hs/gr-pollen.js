// 영원의 온실주 최면의 화분 (한 번): 분홍 꽃가루 고리가 크게 퍼지며 도트 하트들이 쏟아져 나간다. 원점 = 가운데
import { TAU, cycle } from "../../core/index.js";
import { PINK, OUT, heart } from "./_gardpal.js";
const D = 0.9, R = 118;
export const meta = { name: "HS grn pollen burst", desc: "최면의 화분", tags: ["hs"], size: [256, 230], origin: [128, 115], duration: D, loop: false, fps: 15, bg: "ground", options: {} };
export function draw(p, t) {
  const q = t / D, r = R * (0.25 + 0.75 * (1 - (1 - q) ** 2)), a = q < 0.6 ? 1 : 1 - (q - 0.6) / 0.4;
  for (let i = 0; i < 360; i++) { const g = i / 360 * TAU, w = 2 + Math.round(3 * (1 - q)); for (let k = 0; k <= w; k++) { const rr = r - k; p.dot(Math.cos(g) * rr, Math.sin(g) * rr * 0.8, k === 0 || k === w ? PINK[2] : k === 1 ? PINK[6] : PINK[4], a); } }
  for (let i = 0; i < 14; i++) { const g = i * 0.449 + q * 2, d = R * (0.2 + 0.72 * q); heart(p, Math.cos(g) * d, Math.sin(g) * d * 0.8, 2, [PINK[3], PINK[4], PINK[7]], a); }
  cycle(t, D, 30, 4, 0.6, (age, life, rr) => { const u = age / life, g = rr.range(0, TAU), d = rr.range(10, 50) + u * R * 0.9; p.dot(Math.cos(g) * d, Math.sin(g) * d * 0.8, u < 0.5 ? PINK[7] : PINK[5], 1 - u); });
}
