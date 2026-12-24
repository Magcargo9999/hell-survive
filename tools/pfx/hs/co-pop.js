import { TAU, Rng, clamp, ease, cycle, sparkle, WHITE } from "../../core/index.js";
import * as Q from "./_corepal.js";
const D = 0.42;
export const meta = { name: "HS core pop", desc: "핵심 패시브 pop", tags: ["hs"], size: [130, 130], origin: [65, 65], duration: D, loop: false, fps: 20, bg: "ground", options: { k: "GOLD" } };
export function draw(p, t, o) { const C = Q[o.k], u = t / D, a = u > 0.6 ? 1 - (u - 0.6) / 0.4 : 1, q = ease.outCubic(u); if (u < 0.3) p.circle(0, 0, 16 * (1 - u / 0.3) + 3, WHITE);
  Q.ringp(p, 8 + q * 46, Math.max(1, Math.round(7 * (1 - u))), C, 1, a); Q.rays(p, o.n || 12, 9, 6 + q * 22, 18 + q * 42, 3.4 * (1 - u), C, a);
  const G = new Rng(2); for (let i = 0; i < 26; i++) { const g = G.range(0, TAU), d = q * G.range(24, 62); p.circle(Math.cos(g) * d, Math.sin(g) * d, G.range(1, 2.4) * (1 - u), G.chance(0.4) ? C[6] : C[4], a); } }
