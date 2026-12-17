// 떨어지는 유리 씨앗 (반복): 금빛 테를 두른 물방울 모양 유리 — 안에 청록 씨눈이 빛나고, 반짝임이 미끄러진다. 원점 = 가운데
import { TAU } from "../../core/index.js";
import { GLASS, GOLD, OUT } from "./_gardpal.js";
const D = 0.5;
export const meta = { name: "HS grn glass seed", desc: "유리 씨앗", tags: ["hs"], size: [30, 46], origin: [15, 23], duration: D, loop: true, fps: 12, bg: "ground", options: {} };
export function draw(p, t) {
  const ph = t / D;
  for (let y = -18; y <= 18; y++) { const u = (y + 18) / 36, w = 11 * Math.sin(Math.PI * Math.pow(u, 0.8)) * (u > 0.7 ? 1 : 0.85 + 0.15 * u); for (let x = -Math.ceil(w) - 1; x <= Math.ceil(w) + 1; x++) { const e = Math.abs(x) / Math.max(0.5, w); if (e > 1.15) continue; p.px(x, y, e > 1 ? OUT : e > 0.78 ? GOLD[2] : x < -2 && y < 4 ? GLASS[5] : GLASS[3 + (y > 6 ? 0 : 1)]); } }
  const sy = -10 + ph * 22; for (let i = -1; i <= 1; i++) p.dot(-5 + i, sy + i, GLASS[6], 0.9);
  p.circle(0, 4, 3.4, GLASS[1]); p.circle(0, 4, 2.4, GLASS[4]); p.px(-1, 3, GLASS[6]);
}
