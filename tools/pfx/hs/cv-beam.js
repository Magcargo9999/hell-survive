// 속죄의 고통 반사 줄 (반복 · 이어 붙이는 타일): 하얀 심지 둘레로 핏빛 번개가 꿈틀거리며 흐른다. 가로 16px 주기. 원점 = 왼쪽 끝 가운데
import { TAU } from "../../core/index.js";
import { BLOOD, WHITE } from "./_lavapal.js";
const D = 0.3, T = 16;
export const meta = { name: "HS convict beam", desc: "고통의 반사 줄", tags: ["hs"], size: [T, 14], origin: [0, 7], duration: D, loop: true, fps: 20, bg: "ground", options: {} };
export function draw(p, t) {
  const ph = t / D;
  for (let x = 0; x < T; x++) {
    const s1 = Math.sin(TAU * (x / T - ph)) * 3.2, s2 = Math.sin(TAU * (2 * x / T + ph) + 1) * 2.4;
    p.px(x, 0, WHITE); p.px(x, -1, BLOOD[7]); p.px(x, 1, BLOOD[6]);
    p.px(x, Math.round(s1), BLOOD[5]); p.dot(x, Math.round(s1) + (s1 > 0 ? 1 : -1), BLOOD[3], 0.8);
  }
}
