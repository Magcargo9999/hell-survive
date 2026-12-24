import { TAU, Rng, clamp, ease, cycle, sparkle, WHITE } from "../../core/index.js";
import * as Q from "./_corepal.js";
const D = 0.3;
export const meta = { name: "HS core swing", desc: "핵심 패시브 swing", tags: ["hs"], size: [160, 160], origin: [80, 80], duration: D, loop: false, fps: 20, bg: "ground", options: { k: "TEAL" } };
export function draw(p, t, o) { const C = Q[o.k], u = t / D, q = ease.outCubic(clamp(u / 0.6)), a = u > 0.55 ? 1 - (u - 0.55) / 0.45 : 1, R = 66, a0 = -1.5, a1 = -1.5 + 3.1 * q, a2 = a0 + 3.1 * clamp((u - 0.35) / 0.65);
  for (let y = -R - 2; y <= R + 2; y++) for (let x = -R - 2; x <= R + 2; x++) { const d = Math.hypot(x, y), g = Math.atan2(y, x); if (g < a2 || g > a1) continue; const v = clamp((g - a0) / 3.1), w = 34 * Math.sin(Math.PI * clamp(0.06 + v * 0.9)), k = R - d; if (k < -1.4 || k > w) continue; const s = k / w; p.px(x, y, k < 0 ? C[0] : s < 0.12 ? C[6] : s < 0.3 ? C[5] : s < 0.55 ? C[4] : s < 0.78 ? C[3] : ((x + y) & 1) ? C[2] : C[1], a); }
  const G = new Rng(3); for (let i = 0; i < 16; i++) { const g = G.range(a0, a1), d = R + G.range(-8, 10) * u * 1.6; p.circle(Math.cos(g) * d, Math.sin(g) * d, 1.6 * (1 - u), C[5], a); } }
