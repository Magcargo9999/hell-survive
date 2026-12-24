import { TAU, Rng, clamp, ease, cycle, sparkle, WHITE } from "../../core/index.js";
import * as Q from "./_corepal.js";
const D = 0.5;
export const meta = { name: "HS core frost", desc: "핵심 패시브 frost", tags: ["hs"], size: [130, 130], origin: [65, 65], duration: D, loop: false, fps: 20, bg: "ground", options: { k: "ICE" } };
export function draw(p, t, o) { const C = Q.ICE, F = Q.GOLD, u = t / D, q = ease.outCubic(u), a = u > 0.6 ? 1 - (u - 0.6) / 0.4 : 1; p.glow(0, 0, 40 * (1 - u), F[3], 0.6); if (u < 0.35) { p.circle(0, 0, 22 * (1 - u / 0.35), F[4]); p.circle(0, 0, 13 * (1 - u / 0.35), WHITE); }
  const G = new Rng(12); for (let i = 0; i < 15; i++) { const g = (i + G.range(-0.3, 0.3)) / 15 * TAU, d = 8 + q * G.range(26, 48), L = G.range(9, 17) * (1 - u * 0.45), w = L * 0.3, cx = Math.cos(g) * d, cy = Math.sin(g) * d; for (let k = -L / 2; k <= L / 2; k += 0.7) { const ww = w * (1 - Math.abs(k) / (L / 2)); for (let j = -ww - 1; j <= ww + 1; j += 0.7) p.px(cx + Math.cos(g) * k - Math.sin(g) * j, cy + Math.sin(g) * k + Math.cos(g) * j, Math.abs(j) > ww ? C[0] : j < 0 ? C[5] : j < ww * 0.5 ? C[4] : C[2], a); } }
  Q.ringp(p, 6 + q * 50, Math.max(1, Math.round(5 * (1 - u))), C, 1, a * 0.9); }
