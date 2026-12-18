// 쌍두천사 바닥을 훑는 칼날 빛 (반복 · 이어 붙이는 타일): 하얀 칼날 심지 + 금빛 잔광, 바닥 불티. 가로 16px 주기. 원점 = 왼쪽 끝 가운데 (opts.dim = 휘두르기 전 흐린 줄)
import { TAU } from "../../core/index.js";
import { GOLD, CRIM } from "./_holypal.js";
const D = 0.25, T = 16;
export const meta = { name: "HS twa blade", desc: "칼날 빛", tags: ["hs"], size: [T, 12], origin: [0, 6], duration: D, loop: true, fps: 16, bg: "ground", options: { dim: false } };
export function draw(p, t, o = {}) {
  const ph = t / D, dim = !!(o.dim || (o.options && o.options.dim));
  for (let x = 0; x < T; x++) {
    if (dim) { p.px(x, 0, CRIM[3]); if ((x + Math.floor(ph * 16)) % 4 < 2) p.px(x, -1, CRIM[4]); continue; }
    const w = 3 + Math.round(Math.sin(TAU * (x / T - ph)) * 0.8);
    for (let y = -w; y <= w; y++) { const a = Math.abs(y); p.px(x, y, a === 0 ? GOLD[5] : a === 1 ? GOLD[4] : a === w ? GOLD[2] : GOLD[3]); }
    if ((x * 3 + Math.floor(ph * 16)) % 5 === 0) p.px(x, w + 1, GOLD[4]);
  }
}
