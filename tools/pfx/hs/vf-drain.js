// 파리지옥 흡혈 (반복): 빨려 가는 핏방울 — 진홍 방울 + 하얀 반사, 뒤로 핏줄기. +x 방향. 원점 = 방울
import { TAU, cycle } from "../../core/index.js";
import { BLOOD, OUT, WHITE } from "./_lavapal.js";
const D = 0.3;
export const meta = { name: "HS vf drain", desc: "흡혈 핏방울", tags: ["hs"], size: [30, 16], origin: [20, 8], duration: D, loop: true, fps: 16, bg: "ground", options: {} };
export function draw(p, t) {
  for (let i = 0; i < 12; i++) { const u = i / 12, w = 2.6 * (1 - u); for (let y = -Math.ceil(w); y <= Math.ceil(w); y++) if (Math.abs(y) <= w) p.px(-3 - i, y + Math.round(Math.sin(u * 6 - t / D * TAU) * u), u < 0.4 ? BLOOD[5] : BLOOD[4]); }
  p.circle(0, 0, 5, OUT); p.circle(0, 0, 4.2, BLOOD[3]); p.circle(0.5, -0.5, 3, BLOOD[5]); p.px(-1, -2, WHITE); p.px(0, -2, BLOOD[7]);
}
