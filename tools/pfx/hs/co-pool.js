import { TAU, Rng, clamp, ease, cycle, sparkle, WHITE } from "../../core/index.js";
import * as Q from "./_corepal.js";
const D = 0.9;
export const meta = { name: "HS core pool", desc: "핵심 패시브 pool", tags: ["hs"], size: [100, 76], origin: [50, 38], duration: D, loop: true, fps: 20, bg: "ground", options: { k: "SEA" } };
export function draw(p, t, o) { Q.pool(p, 44, 0.66, Q[o.k], t / D, o.b || 5); }
