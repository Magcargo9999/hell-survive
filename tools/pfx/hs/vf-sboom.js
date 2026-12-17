// 굶주린 해골 자폭 (한 번): 핏빛 폭발 — 하얀 섬광 → 진홍 구름이 납작하게 퍼지고, 뼛조각과 핏방울이 튄다. 원점 = 바닥 가운데
import { TAU, cycle } from "../../core/index.js";
import { BLOOD, OUT, WHITE } from "./_lavapal.js";
import { hex } from "../../core/index.js";
const BONE = ["#9a8a74", "#e8dcc8"].map(hex);
const D = 0.5, R = 48;
export const meta = { name: "HS vf skull boom", desc: "해골 자폭", tags: ["hs"], size: [116, 84], origin: [58, 48], duration: D, loop: false, fps: 20, bg: "ground", options: {} };
export function draw(p, t) {
  const q = t / D, r = R * (0.35 + 0.65 * Math.sqrt(q)), a = 1 - q;
  for (let y = -Math.ceil(r); y <= Math.ceil(r * 0.7); y++) for (let x = -Math.ceil(r); x <= Math.ceil(r); x++) {
    const e = Math.hypot(x / r, y / (r * 0.66)); if (e > 1) continue;
    const n = Math.sin(x * 0.7 + y * 0.9 + q * 9) * 0.12;
    if (e > 0.88 - n) p.dot(x, y - 6 * (1 - e), OUT, a); else p.dot(x, y - 6 * (1 - e), q < 0.2 ? (e < 0.5 ? WHITE : BLOOD[7]) : e < 0.4 ? BLOOD[6] : e < 0.7 ? BLOOD[5] : BLOOD[3], a);
  }
  cycle(t, D, 12, 7, 0.45, (age, life, rr) => { const u = age / life, g = rr.range(-3.0, -0.1), d = u * rr.range(30, 56); p.dot(Math.cos(g) * d, Math.sin(g) * d * 0.8 + u * u * 28 - 6, rr.chance(0.4) ? BONE[1] : BLOOD[5], 1 - u * 0.6); });
}
