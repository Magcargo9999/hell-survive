import { TAU, Rng, clamp, ease, cycle, sparkle, WHITE } from "../../core/index.js";
import * as Q from "./_corepal.js";
const D = 0.34;
export const meta = { name: "HS core bite", desc: "핵심 패시브 bite", tags: ["hs"], size: [90, 90], origin: [45, 45], duration: D, loop: false, fps: 20, bg: "ground", options: { k: "RED" } };
export function draw(p, t, o) { const C = Q[o.k], u = t / D, g = u < 0.4 ? 26 * (1 - ease.outCubic(u / 0.4)) + 1 : 1, a = u > 0.75 ? 1 - (u - 0.75) / 0.25 : 1;
  for (const s of [-1, 1]) for (let i = -3; i <= 3; i++) { const x0 = i * 9, L = 19 - Math.abs(i) * 2.6, y0 = s * (g + L); for (let k = 0; k <= L; k++) { const w = 4.6 * (k / L); for (let dx = -Math.ceil(w) - 1; dx <= Math.ceil(w) + 1; dx++) { const e = Math.abs(dx) > w; p.px(x0 + dx, y0 - s * (L - k), e ? C[0] : dx < -w * 0.2 ? WHITE : dx < w * 0.5 ? C[6] : C[5], a); } } }
  if (u > 0.36) { const q = (u - 0.36) / 0.64; Q.rays(p, 9, 3, 6 + q * 14, 12 + q * 30, 2.6 * (1 - q), C, a); } }
