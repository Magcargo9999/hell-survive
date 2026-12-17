// 철식 강철이 자력선 (반복 · 이어 붙이는 타일): 주황 쇳물 심지를 따라 자력 번개가 꿈틀거린다. 가로 16px 주기. 원점 = 왼쪽 끝 가운데
import { TAU } from "../../core/index.js";
import { MOLT, OUT } from "./_ironpal.js";
const D = 0.3, T = 16;
export const meta = { name: "HS steel magnet line", desc: "자력선", tags: ["hs"], size: [T, 12], origin: [0, 6], duration: D, loop: true, fps: 20, bg: "ground", options: {} };
export function draw(p, t) {
  const ph = t / D;
  for (let x = 0; x < T; x++) {
    const s = Math.round(Math.sin(TAU * (x / T * 2 - ph)) * 2.6);
    p.px(x, 1, OUT); p.px(x, 0, MOLT[6]); p.px(x, -1, MOLT[4]);
    p.px(x, s - 2, MOLT[5]); if ((x + Math.floor(ph * 16)) % 4 === 0) p.px(x, -s + 2, MOLT[7]);
  }
}
