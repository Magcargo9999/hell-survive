// 쌍두천사 팔의 금팔찌 (정지): 세로로 선 금 고리 — 테두리 · 빛 반사 · 붉은 보석. 원점 = 가운데
import { GOLD, CRIM, OUT } from "./_holypal.js";
const D = 1.0;
export const meta = { name: "HS twa band", desc: "금팔찌", tags: ["hs"], size: [10, 22], origin: [5, 11], duration: D, loop: true, fps: 1, bg: "ground", options: {} };
export function draw(p) {
  for (let y = -9; y <= 9; y++) for (let x = -3; x <= 3; x++) { const e = Math.abs(x) === 3 || Math.abs(y) === 9; p.px(x, y, e ? OUT : x < -1 ? GOLD[4] : x < 1 ? GOLD[3] : GOLD[2]); }
  p.px(0, 0, CRIM[3]); p.px(0, -1, CRIM[4]); p.px(-2, -6, GOLD[5]);
}
