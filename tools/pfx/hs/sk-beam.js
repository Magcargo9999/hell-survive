// 스켈레톤 마왕 첨탑 결계선 (반복 · 이어 붙이는 타일): 일렁이는 분홍 영혼 실 두 가닥이 꼬이며 흐르고, 영혼 불씨가 실을 따라 달린다. 가로 16px 주기. 원점 = 왼쪽 끝 가운데
import { TAU } from "../../core/index.js";
import { SOUL } from "./_holypal.js";
const D = 0.4, T = 16;
export const meta = { name: "HS skel beam", desc: "첨탑 결계선", tags: ["hs"], size: [T, 16], origin: [0, 8], duration: D, loop: true, fps: 15, bg: "ground", options: {} };
export function draw(p, t) {
  const ph = t / D;
  for (let x = 0; x < T; x++) {
    const a = Math.round(Math.sin(TAU * (x / T - ph)) * 3), b = -a;
    p.px(x, a, SOUL[6]); p.px(x, a + 1, SOUL[4]); p.px(x, a - 1, SOUL[3]);
    p.px(x, b, SOUL[5]); p.px(x, b + 1, SOUL[3]);
    if ((x + Math.floor(ph * 16)) % 8 === 0) { p.px(x, a, SOUL[7]); p.px(x, a - 2, SOUL[6]); }
  }
}
