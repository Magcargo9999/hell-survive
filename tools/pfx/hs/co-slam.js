import { TAU, Rng, clamp, ease, cycle, sparkle, WHITE } from "../../core/index.js";
import * as Q from "./_corepal.js";
const D = 0.42;
export const meta = { name: "HS core slam", desc: "핵심 패시브 slam", tags: ["hs"], size: [120, 90], origin: [60, 50], duration: D, loop: false, fps: 20, bg: "ground", options: { k: "VIO" } };
export function draw(p, t, o) { const C = Q[o.k], u = t / D, a = u > 0.55 ? 1 - (u - 0.55) / 0.45 : 1, q = ease.outCubic(u); Q.ringp(p, 8 + q * 46, Math.max(1, Math.round(9 * (1 - u))), C, 0.55, a);
  const G = new Rng(6); for (let i = 0; i < 20; i++) { const g = G.range(0, TAU), d = 8 + q * G.range(16, 46), z = G.range(20, 46) * Math.sin(Math.PI * clamp(u * 1.05)), r = G.range(1.6, 4) * (1 - u * 0.8), x = Math.cos(g) * d, y = Math.sin(g) * d * 0.55 - z; p.circle(x, y, r + 1, C[0], a); p.circle(x, y, r, G.chance(0.5) ? C[2] : C[3], a); p.px(x - 1, y - 1, C[5], a); }
  if (u < 0.25) p.circle(0, 0, 12 * (1 - u / 0.25), C[6]); }
