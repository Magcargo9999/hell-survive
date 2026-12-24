import { TAU, Rng, clamp, ease, cycle, sparkle, WHITE } from "../../core/index.js";
import * as Q from "./_corepal.js";
const D = 0.3;
export const meta = { name: "HS core split", desc: "핵심 패시브 split", tags: ["hs"], size: [80, 80], origin: [40, 40], duration: D, loop: true, fps: 20, bg: "ground", options: { k: "ROCK" } };
export function draw(p, t, o) { const C = Q.ROCK, T = Q.TEAL, ph = t / D; for (let x = -36; x <= 20; x++) { const w = 3 + 5 * (x + 36) / 56, z = Math.sin(x * 0.5) * 3; for (let y = -w; y <= w; y++) p.px(x, y + z, Math.abs(y) > w - 1.4 ? C[0] : Math.abs(y) > w - 3 ? T[2] : T[4]); }
  const G = new Rng(8); for (let i = 0; i < 13; i++) { const a = G.range(-1.25, 1.25), d = 20 + 8 * Math.cos(a), k = 0.75 + 0.25 * Math.sin(ph * TAU + i * 2), r = G.range(4, 7.5) * k, x = Math.cos(a) * d + 4, y = Math.sin(a) * d * 1.35; p.circle(x, y, r + 1, C[0]); p.circle(x, y, r, C[2]); p.circle(x + r * 0.2, y - r * 0.25, r * 0.65, C[4]); p.px(x + r * 0.3, y - r * 0.5, C[6]); }
  cycle(t, D, 10, 3, 0.28, (age, life, r) => { const q = age / life; p.circle(r.range(-16, 26), r.range(-28, 28) - q * 8, 1.8 * (1 - q), r.chance(0.5) ? C[4] : T[5]); }); }
