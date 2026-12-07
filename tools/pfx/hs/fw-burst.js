// hell survive v10.89 포식자의 파도 — 물기둥 폭발 (시작·끝, 한 번). 바닥 원근 0.6, 고리 R 80. 물기둥 가시가 솟았다 무너지고 물방울이 흩어진다
import { band, flare, clamp, ease, smooth, Rng, TAU, WHITE } from "../../core/index.js";
import { DEEP as C, VOID as V } from "./_fwpal.js";
const R = 80, SY = 0.6, D = 0.7;
export const meta = { name: "HS fish burst", desc: "포식자의 파도 물기둥", tags: ["hs"], size: [2 * R + 50, 2 * R * SY + 120], origin: [R + 25, R * SY + 95], duration: D, loop: false, fps: 24, bg: "ground", options: {} };
export function draw(p, t) {
  const u = clamp(t / 0.45), r = 10 + (R - 10) * ease.outCubic(u), k = 1 - smooth(0.5, 1, t / D);
  if (t < 0.1) flare(p, 0, -10, 20 * (1 - t / 0.1), 1 - t / 0.1, C);
  p.glow(0, 0, r, V[1], 0.25 * k);
  band(p, 0, 0, r, SY, Math.max(1.5, 8 * (1 - u)), k, [C[3], C[4], C[5], WHITE], () => true, u < 0.12);
  band(p, 0, 0, r * 0.8, SY, Math.max(1, 3 * (1 - u)), 0.7 * k, [V[0], V[1], V[2], V[3]]);
  const G = new Rng(11);
  for (let i = 0; i < 14; i++) {   // 물기둥 가시
    const a = (i / 14) * TAU + G.range(-0.1, 0.1), rr = r * G.range(0.85, 1.0), h = (28 + G.range(0, 30)) * Math.sin(clamp(t / 0.5) * Math.PI) * (i % 2 ? 0.7 : 1);
    if (h < 1) continue;
    const bx = Math.cos(a) * rr, by = Math.sin(a) * rr * SY;
    for (let yy = 0; yy < h; yy++) { const w = Math.round(2.6 * (1 - yy / h)); for (let xx = -w; xx <= w; xx++) p.px(bx + xx, by - yy, yy > h - 3 ? WHITE : xx === -w ? C[3] : xx === w ? C[6] : C[5]); }
  }
  const g = new Rng(5);   // 흩어지는 물방울 (한꺼번에 튀어 포물선)
  for (let i = 0; i < 44; i++) {
    const L = g.range(0.4, 0.65), q = t / L, a = g.range(0, TAU), v = g.range(40, 110), up = g.range(0.6, 1.3), c = g.chance(0.3) ? WHITE : C[g.chance(0.5) ? 6 : 5];
    if (q >= 1) continue;
    p.dot(Math.cos(a) * v * q * 1.4, Math.sin(a) * v * q * SY - (110 * q - 110 * q * q) * up, c, 1 - q);
  }
}
