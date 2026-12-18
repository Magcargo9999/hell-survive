// 마안군주 안광 (반복 · 이어 붙이는 타일): 하얀 심지 → 분홍 → 자홍 띠 + 어두운 테두리, 핏발 같은 잔결이 흐른다. 가로 16px 주기. 원점 = 왼쪽 끝 가운데
import { TAU } from "../../core/index.js";
import { SOUL, OUT } from "./_holypal.js";
const D = 0.2, T = 16;
export const meta = { name: "HS eye laser", desc: "마안 안광", tags: ["hs"], size: [T, 18], origin: [0, 9], duration: D, loop: true, fps: 20, bg: "ground", options: {} };
export function draw(p, t) {
  const ph = t / D;
  for (let x = 0; x < T; x++) {
    const w = 7 + Math.round(Math.sin(TAU * (x / T * 2 - ph)) * 1);
    for (let y = -w; y <= w; y++) { const a = Math.abs(y); p.px(x, y, a === w ? OUT : a <= 1 ? SOUL[7] : a <= 2 ? SOUL[6] : a <= 4 ? SOUL[5] : SOUL[3]); }
    if ((x * 7 + Math.floor(ph * 20)) % 9 === 0) p.px(x, 3, SOUL[6]);
  }
}
