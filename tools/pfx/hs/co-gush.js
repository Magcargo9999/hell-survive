import { TAU, Rng, clamp, ease, cycle, sparkle, WHITE } from "../../core/index.js";
import * as Q from "./_corepal.js";
const D = 0.5;
export const meta = { name: "HS core gush", desc: "핵심 패시브 gush", tags: ["hs"], size: [100, 130], origin: [50, 100], duration: D, loop: false, fps: 20, bg: "ground", options: { k: "SEA" } };
export function draw(p, t, o) { const C = Q[o.k], u = t / D, a = u > 0.65 ? 1 - (u - 0.65) / 0.35 : 1, h = 78 * Math.sin(Math.PI * clamp(0.12 + u * 0.85)), W = 17 * (1 - u * 0.4); Q.ringp(p, 10 + ease.outCubic(u) * 34, Math.max(1, Math.round(6 * (1 - u))), C, 0.5, a);
  for (let i = 0; i < h; i++) { const v = i / h, w = W * (1 - v * 0.35) + Math.sin(i * 0.4 - u * 24) * 1.6 + (v > 0.85 ? 5 : 0); for (let x = -w - 1; x <= w + 1; x++) { const e = Math.abs(x) / w; p.px(x, -i, e > 1 ? C[1] : v > 0.86 ? C[6] : e > 0.72 ? C[3] : Math.sin(i * 0.35 - u * 30 + x * 0.6) > 0.5 ? C[5] : C[4], a); } }
  const G = new Rng(4); for (let i = 0; i < 18; i++) { const g = G.range(-1.4, 1.4), s = G.range(10, 34) * u; p.circle(Math.sin(g) * (14 + s), -h * G.range(0.6, 1) - 14 * Math.sin(Math.PI * u) + 40 * u * u, 2.2 * (1 - u) + 0.5, G.chance(0.5) ? C[6] : C[5], a); } }
