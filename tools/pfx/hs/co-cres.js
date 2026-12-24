import { TAU, Rng, clamp, ease, cycle, sparkle, WHITE } from "../../core/index.js";
import * as Q from "./_corepal.js";
const D = 0.3;
export const meta = { name: "HS core cres", desc: "핵심 패시브 cres", tags: ["hs"], size: [110, 110], origin: [55, 55], duration: D, loop: true, fps: 20, bg: "ground", options: { k: "RED" } };
export function draw(p, t, o) { const C = Q[o.k], ph = t / D; p.glow(20, 0, 34, C[4], 0.3); Q.crescent(p, 0, 48 + Math.sin(ph * TAU), o.thin ? 13 : 19, o.thin ? 1.0 : 1.28, C, ph);
  cycle(t, D, 9, 4, 0.28, (age, life, r) => { const q = age / life, a = r.range(-1, 1), d = 40 - q * 26; p.dot(Math.cos(a) * d, Math.sin(a) * d * 1.05, r.chance(0.4) ? C[5] : C[3], 1 - q * 0.7); }); }
