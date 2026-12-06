import { PAL } from "../../core/index.js";
import { make } from "./_lilcircle.js";
const R = 76, SY = 0.8;
export const meta = { name: "Lil frost zone", desc: "릴세르카 결정화 영역", tags: ["hs"], size: [2 * R + 30, Math.round(2 * R * SY) + 60], origin: [R + 15, Math.round(R * SY) + 40], duration: 4, loop: true, fps: 10, bg: "ground", options: { palette: PAL.ice } };
export const draw = make({ R, SY, D: 4, sym: 6, NR: 12, NS: 24, pat: [0, 3], star: 2, crystals: 6, motesN: 40 });
