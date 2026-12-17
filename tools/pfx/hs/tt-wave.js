// 티탄 대지 강타 충격파 (반복 · 이어 붙이는 타일): 갈라진 바닥 위로 심연 보라 파동 띠 — 하얀 물마루 · 튀는 돌조각. 가로 16px 주기. 원점 = 왼쪽 끝 가운데
import { TAU } from "../../core/index.js";
import { VOID, OUT } from "./_gardpal.js";
const D = 0.3, T = 16;
export const meta = { name: "HS ttn wave", desc: "중력 충격파", tags: ["hs"], size: [T, 28], origin: [0, 14], duration: D, loop: true, fps: 16, bg: "ground", options: {} };
export function draw(p, t) {
  const ph = t / D;
  for (let x = 0; x < T; x++) {
    const w = 10 + Math.round(Math.sin(TAU * (x / T * 2 - ph)) * 1.6);
    for (let y = -w; y <= w; y++) { const a = Math.abs(y), u = (y + w) / (2 * w); p.px(x, y, a === w ? OUT : u < 0.14 ? VOID[7] : u < 0.3 ? VOID[6] : u < 0.55 ? VOID[5] : u < 0.8 ? VOID[4] : VOID[3]); }
    if ((x * 7 + Math.floor(ph * 18)) % 6 === 0) { p.px(x, -w - 2, VOID[6]); p.px(x, -w - 3, VOID[4]); }
  }
}
