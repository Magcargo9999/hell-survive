// 쌍두천사 대리석 팔 (반복 · 이어 붙이는 타일): 금 간 흰 대리석 원기둥 — 위는 밝고 아래는 그늘, 핏빛 실금. 가로 16px 주기(정지). 원점 = 왼쪽 끝 가운데
import { MARB, CRIM, OUT } from "./_holypal.js";
const D = 1.0, T = 16;
export const meta = { name: "HS twa arm", desc: "대리석 팔", tags: ["hs"], size: [T, 16], origin: [0, 8], duration: D, loop: true, fps: 1, bg: "ground", options: {} };
export function draw(p) {
  for (let x = 0; x < T; x++) for (let y = -7; y <= 7; y++) {
    const a = Math.abs(y), c = a === 7 ? OUT : y < -4 ? MARB[5] : y < -1 ? MARB[4] : y < 3 ? MARB[3] : y < 6 ? MARB[2] : MARB[1];
    p.px(x, y, c);
  }
  for (const [x, y] of [[3, -2], [4, -1], [4, 0], [5, 1], [11, 3], [12, 2], [12, 1]]) p.px(x, y, CRIM[2]);
  p.px(8, -5, MARB[5]); p.px(9, -5, MARB[5]);
}
