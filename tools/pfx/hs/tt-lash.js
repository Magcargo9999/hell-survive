// 티탄 사슬 채찍 궤적 (반복 · 이어 붙이는 타일): 보라 빛 꼬리를 끄는 굵은 쇠사슬 고리. 가로 16px 주기. 원점 = 왼쪽 끝 가운데
import { TAU } from "../../core/index.js";
import { VOID, OUT } from "./_gardpal.js";
import { hex } from "../../core/index.js";
const IRN = ["#1e1a26", "#3c3648", "#6a6278", "#a49cb4"].map(hex);
const D = 0.25, T = 16;
export const meta = { name: "HS ttn lash", desc: "사슬 채찍 궤적", tags: ["hs"], size: [T, 20], origin: [0, 10], duration: D, loop: true, fps: 16, bg: "ground", options: {} };
export function draw(p, t) {
  for (let x = 0; x < T; x++) for (let y = -8; y <= 8; y++) { const a = Math.abs(y); if (a > 6) p.dot(x, y, VOID[3], 0.6); else if (a > 4) p.px(x, y, VOID[4]); }
  for (let y = -4; y <= 4; y++) for (let x = 1; x <= 9; x++) { const e = ((x - 5) / 4.5) ** 2 + (y / 4) ** 2, i = ((x - 5) / 2.4) ** 2 + (y / 1.6) ** 2; if (e > 1 || i < 1) continue; p.px(x, y, e > 0.72 ? OUT : y < 0 ? IRN[3] : IRN[2]); }   // 정면 고리
  for (let x = 9; x <= 15; x++) for (let y = -2; y <= 2; y++) p.px(x, y, Math.abs(y) === 2 ? OUT : y < 0 ? IRN[3] : IRN[1]);   // 옆 고리
}
