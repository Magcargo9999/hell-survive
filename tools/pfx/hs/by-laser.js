// 업경 파편 빛줄기 (반복 · 이어 붙이는 타일): 하얀 심지 · 분홍 · 진홍 · 어두운 테두리 띠, 거울 조각 반짝임이 흐른다. 가로 16px 주기. 원점 = 왼쪽 끝 가운데
import { TAU } from "../../core/index.js";
import { CRIM, OUT } from "./_ironpal.js";
const D = 0.25, T = 16;
export const meta = { name: "HS byu laser", desc: "업경 빛줄기", tags: ["hs"], size: [T, 16], origin: [0, 8], duration: D, loop: true, fps: 20, bg: "ground", options: {} };
export function draw(p, t) {
  const ph = t / D;
  for (let x = 0; x < T; x++) {
    const w = 6 + Math.round(Math.sin(TAU * (x / T - ph)) * 0.8);
    for (let y = -w; y <= w; y++) { const a = Math.abs(y); p.px(x, y, a === w ? OUT : a <= 1 ? CRIM[7] : a <= 2 ? CRIM[6] : a <= 4 ? CRIM[5] : CRIM[3]); }
    if ((x * 7 + Math.floor(ph * 32)) % 11 === 0) p.px(x, -3, CRIM[7]);
  }
}
