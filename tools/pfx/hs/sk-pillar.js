// 스켈레톤 마왕 영혼 불기둥 (한 번): 바닥 고리가 열리고 분홍 영혼불 기둥이 치솟았다가 흩어진다 — 기둥 안에 해골 연기가 떠오른다. 원점 = 밑동
import { TAU, cycle } from "../../core/index.js";
import { SOUL, OUT } from "./_holypal.js";
const D = 0.9, H = 96;
export const meta = { name: "HS skel soul pillar", desc: "영혼 불기둥", tags: ["hs"], size: [52, H + 18], origin: [26, H + 8], duration: D, loop: false, fps: 18, bg: "ground", options: {} };
export function draw(p, t) {
  const q = t / D, rise = Math.min(1, q / 0.18), a = q < 0.6 ? 1 : 1 - (q - 0.6) / 0.4, h = H * rise;
  for (let x = -16; x <= 16; x++) for (let y = -5; y <= 5; y++) { const e = (x / 16) ** 2 + (y / 5) ** 2; if (e <= 1) p.dot(x, y, e > 0.7 ? SOUL[2] : SOUL[3], a); }
  for (let i = 0; i < h; i++) {
    const u = i / H, w = 13 * (1 - u * 0.5) * (0.85 + 0.15 * Math.sin(u * 14 - q * 30)) * (q > 0.6 ? 1 - (q - 0.6) : 1);
    for (let dx = -Math.ceil(w) - 1; dx <= Math.ceil(w) + 1; dx++) {
      const e = Math.abs(dx) / Math.max(0.5, w); if (e > 1.15) continue;
      const fl = Math.sin(dx * 1.4 + Math.sin(i * 0.12 - q * 18) * 2) > 0.8;
      p.dot(dx, -i, e > 1 ? SOUL[2] : e > 0.7 ? SOUL[4] : fl ? SOUL[7] : e < 0.35 ? SOUL[6] : SOUL[5], a);
    }
  }
  if (q > 0.15 && q < 0.75) { const sy = -20 - (q - 0.15) * 90; for (const [x, y] of [[-2, 0], [2, 0], [-3, -2], [-1, -3], [1, -3], [3, -2], [-2, 2], [0, 2], [2, 2]]) p.dot(x, sy + y, OUT, a * 0.8); }   // 떠오르는 해골 얼굴
  cycle(t, D, 14, 3, 0.5, (age, life, r) => { const u = age / life; p.dot(r.range(-12, 12), -r.range(10, H) * rise - u * 20, u < 0.5 ? SOUL[7] : SOUL[5], (1 - u) * a); });
}
