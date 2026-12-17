// 티탄 중력 충격 (한 번): 보라 중력 고리가 바닥을 누르며 퍼지고, 돌조각이 떠올랐다 떨어진다. 원점 = 가운데
import { TAU, cycle } from "../../core/index.js";
import { VOID, OUT } from "./_gardpal.js";
import { hex } from "../../core/index.js";
const STONE = ["#2a2230", "#4c4256", "#7a6e84"].map(hex);
const D = 0.6, R = 50;
export const meta = { name: "HS ttn ring", desc: "중력 충격", tags: ["hs"], size: [120, 92], origin: [60, 46], duration: D, loop: false, fps: 18, bg: "ground", options: {} };
export function draw(p, t) {
  const q = t / D, r = R * (0.4 + 0.65 * Math.sqrt(q)), a = 1 - q;
  for (let i = 0; i < 260; i++) { const g = i / 260 * TAU; for (let k = 0; k < 4; k++) { const rr = r - k; p.dot(Math.cos(g) * rr, Math.sin(g) * rr / 1.5, k === 0 ? VOID[7] : k === 1 ? VOID[6] : k === 2 ? VOID[4] : OUT, a); } }
  for (let y = -Math.ceil(r / 1.5); y <= Math.ceil(r / 1.5); y++) for (let x = -Math.ceil(r); x <= Math.ceil(r); x++) { const e = Math.hypot(x / r, y / (r / 1.5)); if (e < 0.9 && ((x + y) & 1) === 0) p.dot(x, y, VOID[2], a * 0.8); }
  cycle(t, D, 10, 4, 0.55, (age, life, rr) => { const u = age / life, g = rr.range(0, TAU), d = rr.range(10, R * 0.9); const s = rr.range(1, 2.5); p.circle(Math.cos(g) * d, Math.sin(g) * d / 1.5 - Math.sin(u * Math.PI) * 18, s + 0.8, OUT, 1 - u * 0.5); p.circle(Math.cos(g) * d, Math.sin(g) * d / 1.5 - Math.sin(u * Math.PI) * 18, s, STONE[1 + (rr.chance(0.5) ? 1 : 0)], 1 - u * 0.5); });
}
