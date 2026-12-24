import { TAU, Rng, clamp, ease, cycle, sparkle, WHITE } from "../../core/index.js";
import * as Q from "./_corepal.js";
const D = 0.22;
export const meta = { name: "HS core tip", desc: "핵심 패시브 tip", tags: ["hs"], size: [110, 60], origin: [55, 30], duration: D, loop: false, fps: 20, bg: "ground", options: { k: "VIO" } };
export function draw(p, t, o) { const C = Q[o.k], u = t / D, L = 48 * ease.outCubic(clamp(u / 0.5)), a = u > 0.5 ? 1 - (u - 0.5) / 0.5 : 1; for (let x = -L; x <= L; x++) { const w = (6.5 - 4 * u) * Math.pow(1 - Math.abs(x) / (L + 1), 0.7), z = Math.pow(x / 48, 2) * 8; for (let y = -w - 1; y <= w + 1; y++) p.px(x, y + z, Math.abs(y) > w ? C[1] : Math.abs(y) < w * 0.45 ? WHITE : C[5], a); }
  if (u < 0.6) sparkle(p, 0, 0, 14 * (1 - u), WHITE, C[5], 1); }
