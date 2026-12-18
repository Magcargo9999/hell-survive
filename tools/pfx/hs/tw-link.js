// 쌍두천사 피눈물 그물 실 (반복 · 이어 붙이는 타일): 맥박치는 핏빛 실 — 핏방울이 실을 따라 흐른다. 가로 16px 주기. 원점 = 왼쪽 끝 가운데
import { TAU } from "../../core/index.js";
import { CRIM } from "./_holypal.js";
const D = 0.5, T = 16;
export const meta = { name: "HS twa blood link", desc: "피눈물 그물 실", tags: ["hs"], size: [T, 8], origin: [0, 4], duration: D, loop: true, fps: 12, bg: "ground", options: {} };
export function draw(p, t) {
  const ph = t / D;
  for (let x = 0; x < T; x++) { const y = Math.round(Math.sin(TAU * (x / T)) * 1); p.px(x, y, CRIM[3]); p.px(x, y + 1, CRIM[1]); }
  const dx = Math.floor(ph * T) % T, dy = Math.round(Math.sin(TAU * (dx / T)) * 1); p.px(dx, dy - 1, CRIM[5]); p.px(dx, dy, CRIM[4]); p.px(dx + 1, dy, CRIM[4]);
}
