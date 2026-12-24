import { TAU, Rng, clamp, ease, cycle, sparkle, WHITE } from "../../core/index.js";
import * as Q from "./_corepal.js";
const D = 0.6;
export const meta = { name: "HS core weak", desc: "핵심 패시브 weak", tags: ["hs"], size: [50, 50], origin: [25, 25], duration: D, loop: true, fps: 20, bg: "ground", options: { k: "GOLD" } };
export function draw(p, t, o) { const C = Q[o.k], ph = t / D, r = 13 + 2 * Math.sin(ph * TAU); p.glow(0, 0, 20, C[4], 0.5);
  for (let i = 0; i < 4; i++) { const a = i * TAU / 4 + TAU / 8, x = Math.cos(a) * r, y = Math.sin(a) * r; for (let k = -5; k <= 5; k++) for (let j = 0; j < 3; j++) { const px = x + Math.cos(a + 1.571) * k - Math.cos(a) * j, py = y + Math.sin(a + 1.571) * k - Math.sin(a) * j; p.px(px, py, j === 0 ? C[1] : C[4]); } }
  for (let d = 7; d >= 0; d--) for (let k = -d; k <= d; k++) { const c = d === 7 ? C[0] : d > 4 ? C[3] : d > 2 ? C[4] : WHITE; const e = d - Math.abs(k); p.px(k, e, c); p.px(k, -e, c); }
  sparkle(p, 0, 0, 5 + 2 * Math.sin(ph * TAU * 2), WHITE, C[5], 0.8); }
