// 되돌아온 물살 탄 (반복): 하얀 물방울 머리 + 하늘빛 테두리, 뒤로 물보라 꼬리. +x 방향. 원점 = 머리
import { TAU, cycle } from "../../core/index.js";
import { SEA, FOAM, OUT } from "./_seapal.js";
const D = 0.3;
export const meta = { name: "HS kg bolt", desc: "물살 탄", tags: ["hs"], size: [34, 18], origin: [24, 9], duration: D, loop: true, fps: 20, bg: "ground", options: {} };
export function draw(p, t) {
  const ph = t / D;
  for (let i = 0; i < 18; i++) { const u = i / 18, x = -4 - u * 18, w = 4.5 * (1 - u) + 0.5, s = Math.sin(u * 8 - ph * TAU) * 1.5 * u; for (let y = -Math.ceil(w); y <= Math.ceil(w); y++) { const e = Math.abs(y) / w; if (e > 1) continue; p.px(x, y + s, e < 0.4 ? (u < 0.4 ? FOAM : SEA[6]) : SEA[4]); } }
  p.circle(0, 0, 6.5, OUT); p.circle(0, 0, 5.6, SEA[5]); p.circle(0.5, -0.5, 4, SEA[7]); p.circle(1, -1, 2, FOAM);
  cycle(t, D, 5, 3, 0.25, (age, life, r) => { const q = age / life; p.px(-6 - q * 16, r.range(-6, 6) * q, FOAM); });
}
