import { PAL } from "../../core/index.js";
import { make } from "./_lilcircle.js";
const R = 184, SY = 1;
export const meta = { name: "Lil ballroom", desc: "릴세르카 백한의 무도회 바닥", tags: ["hs"], size: [2 * R + 30, 2 * R + 60], origin: [R + 15, R + 40], duration: 8, loop: true, fps: 6, bg: "ground", options: { palette: PAL.ice } };
export const draw = make({ R, SY, D: 8, sym: 8, NR: 24, NS: 32, pat: [1, 5, 6], star: 2, inner: 0.62, rings: [0.74, 0.42, 0.3], crystals: 8, motesN: 70 });
