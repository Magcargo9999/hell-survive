// 타락천사 심판의 빛 (반복 · 이어 붙이는 타일): 하얀 심지 · 금빛 띠 · 흩날리는 빛 조각. 가로 16px 주기. 원점 = 왼쪽 끝 가운데
import { TAU } from "../../core/index.js";
import { GOLD } from "./_holypal.js";
const D = 0.25, T = 16;
export const meta = { name: "HS angel judge", desc: "심판의 빛", tags: ["hs"], size: [T, 14], origin: [0, 7], duration: D, loop: true, fps: 16, bg: "ground", options: {} };
export function draw(p, t) {
  const ph = t / D;
  for (let x = 0; x < T; x++) {
    const w = 4 + Math.round(Math.sin(TAU * (x / T - ph)) * 1);
    for (let y = -w; y <= w; y++) { const a = Math.abs(y); p.px(x, y, a <= 1 ? GOLD[5] : a <= 2 ? GOLD[4] : a < w ? GOLD[3] : GOLD[2]); }
    if ((x * 5 + Math.floor(ph * 16)) % 7 === 0) p.px(x, -w - 1, GOLD[4]);
  }
}
