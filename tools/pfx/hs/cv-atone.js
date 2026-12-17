// 영벌의 화염죄수 속죄의 고통 (반복): 몸을 감싼 핏빛 타원 고리(굵은 띠 + 안쪽으로 흐르는 점선)가 맥박치고, 고리 둘레로 붉은 불꽃 혀가 치솟으며, 고통의 불티가 휘감아 오른다. 원점 = 발 가운데
import { TAU, cycle } from "../../core/index.js";
import { BLOOD, OUT, WHITE } from "./_lavapal.js";
const D = 0.8, RX = 96, RY = 108, CY = -55;
export const meta = { name: "HS convict atone", desc: "속죄의 고통 오라", tags: ["hs"], size: [230, 270], origin: [115, 180], duration: D, loop: true, fps: 12, bg: "ground", options: {} };
export function draw(p, t) {
  const ph = t / D, pu = 0.5 + 0.5 * Math.sin(ph * TAU * 2);
  p.glow(0, CY, 100, BLOOD[3], 0.16 + 0.1 * pu);
  const N = 520;
  for (let i = 0; i < N; i++) {   // 굵은 고리 (바깥 어두운 테 → 진홍 → 밝은 속)
    const a = i / N * TAU, c = Math.cos(a), s = Math.sin(a);
    for (let k = -3; k <= 3; k++) { const x = c * (RX + k), y = CY + s * (RY + k); p.px(x, y, Math.abs(k) === 3 ? OUT : Math.abs(k) === 2 ? BLOOD[3] : k === 0 ? (pu > 0.5 ? BLOOD[7] : BLOOD[6]) : BLOOD[5]); }
    if (((i + Math.floor(ph * 52)) % 13) < 6) { const x = c * (RX - 9), y = CY + s * (RY - 9); p.px(x, y, BLOOD[5]); p.px(x, y + 1, BLOOD[3]); }   // 안쪽으로 흐르는 점선
  }
  for (let k = 0; k < 18; k++) {   // 고리 둘레의 붉은 불꽃 혀
    const a = k / 18 * TAU, x = Math.cos(a) * RX, y = CY + Math.sin(a) * RY - 2, h = 16 + 10 * Math.sin(ph * TAU * 2 + k * 1.7);
    for (let i = 0; i < h; i++) { const u = i / h, w = 4 * Math.pow(Math.sin(Math.PI * Math.min(1, u * 0.9 + 0.15)), 0.8) * Math.pow(1 - u, 0.4) + 0.3, cx = x + Math.sin(u * 4 + k + ph * TAU) * 2 * u;
      for (let dx = -Math.ceil(w) - 1; dx <= Math.ceil(w) + 1; dx++) { const e = Math.abs(dx) / Math.max(0.5, w); if (e > 1.25) continue; p.px(Math.round(cx + dx), y - i, e > 1 ? BLOOD[2] : e > 0.6 ? BLOOD[4] : u < 0.35 ? BLOOD[6] : u < 0.7 ? BLOOD[5] : BLOOD[4]); } }
  }
  cycle(t, D, 40, 21, 0.7, (age, life, r) => {   // 안쪽에서 휘감아 오르는 고통의 불티
    const q = age / life, a = r.range(0, TAU) + q * 2.5, d = r.range(26, 80) * (1 - q * 0.4), X = Math.cos(a) * d, Y = CY + Math.sin(a) * d * 1.1 - q * 44;
    p.px(X, Y, q < 0.3 ? WHITE : q < 0.6 ? BLOOD[6] : BLOOD[5]); if (q < 0.6) p.px(X, Y + 1, BLOOD[4]);
  });
}
