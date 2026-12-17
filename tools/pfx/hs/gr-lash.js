// 가시 덩굴 채찍 (반복 · 이어 붙이는 타일): 꼬인 덩굴 줄기 두 가닥 + 붉은 가시 + 작은 보라 꽃. 가로 16px 주기. 원점 = 왼쪽 끝 가운데
import { TAU } from "../../core/index.js";
import { VINE, PINK, OUT } from "./_gardpal.js";
const D = 0.4, T = 16;
export const meta = { name: "HS grn vine", desc: "가시 덩굴", tags: ["hs"], size: [T, 16], origin: [0, 8], duration: D, loop: true, fps: 10, bg: "ground", options: {} };
export function draw(p, t) {
  const ph = t / D;
  for (let x = 0; x < T; x++) {
    const s1 = Math.round(Math.sin(TAU * (x / T + ph * 0)) * 2.2), s2 = -s1;
    for (const s of [s2, s1]) { p.px(x, s - 2, OUT); p.px(x, s - 1, VINE[4]); p.px(x, s, VINE[3]); p.px(x, s + 1, VINE[2]); p.px(x, s + 2, OUT); }
  }
  for (const [x, up] of [[3, 1], [11, -1]]) { const y = up * 4; p.px(x, y, VINE[4]); p.px(x, y + up, PINK[3]); p.px(x + 1, y + up * 2, PINK[4]); }   // 가시
  const fx = 7, fy = 0; for (const [dx, dy] of [[0, -1], [1, 0], [0, 1], [-1, 0]]) p.px(fx + dx, fy + dy, PINK[4 + (Math.floor(ph * 2) % 2)]); p.px(fx, fy, PINK[7]);
}
