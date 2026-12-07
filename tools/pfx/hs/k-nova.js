// hell survive v10.88 충격파 (스킬 카드): 내 둘레로 터져 나가는 불의 충격파 고리 + 파편 (한 번) — R 100, 게임은 반경/100 배
import { PAL, fit, band, flare, clamp, ease, smooth, Rng, TAU, WHITE } from "../../core/index.js";
const R = 100, SY = 1, D = 0.55;
export const meta = { name: "HS nova", desc: "충격파", tags: ["hs"], size: [2 * R + 30, 2 * R + 30], origin: [R + 15, R + 15], duration: D, loop: false, fps: 24, bg: "ground", options: { palette: PAL.fire } };
export function draw(p, t, o) {
  const C = fit(o.palette, 8), u = clamp(t / 0.42), r = 6 + (R - 6) * ease.outCubic(u), k = 1 - smooth(0.55, 1, t / D);
  if (t < 0.12) { flare(p, 0, 0, 14 * (1 - t / 0.12), 0.8 * (1 - t / 0.12), C); p.circle(0, 0, 4 * (1 - t / 0.12) + 1, WHITE); }
  p.glow(0, 0, r * 0.9, C[4], 0.25 * k);
  band(p, 0, 0, r, SY, Math.max(1.5, 12 * (1 - u)), 1.1 * k, [C[3], C[4], C[5], C[7]], () => true, u < 0.15);
  if (u > 0.08) band(p, 0, 0, r * 0.7, SY, Math.max(1, 4 * (1 - u)), 0.6 * k, [C[2], C[3], C[4], C[6]]);
  const R2 = new Rng(7);
  for (let i = 0; i < 40; i++) { const a = R2.range(0, TAU), sp = R2.range(0.75, 1.15), d = r * sp; p.dot(Math.cos(a) * d, Math.sin(a) * d * SY, R2.chance(0.4) ? C[6] : C[5], k * (u < 1 ? 1 : 0.5)); }
}
