// hell survive v10.88 빙결 (스킬 카드 · 적에게 씌우는 얼음 껍질): 얼음 덩어리 윤곽 + 결정 면 + 발밑 서리 가시 + 반짝이는 빛 (반복). 원점 = 발밑, 폭 40 · 높이 46
import { PAL, fit, TAU, WHITE, sparkle, crystal } from "../../core/index.js";
const W = 20, H = 46, D = 1.6;
export const meta = { name: "HS ice shell", desc: "빙결 얼음 껍질", tags: ["hs"], size: [64, 66], origin: [32, 58], duration: D, loop: true, fps: 8, bg: "ground", options: { palette: PAL.ice } };
export function draw(p, t, o) {
  const C = fit(o.palette, 8), ph = t / D, cy = -H / 2;
  for (let y = -H; y <= 0; y++) for (let x = -W - 2; x <= W + 2; x++) {   // 깎인 얼음 덩어리 (팔각형 비슷하게)
    const nx = Math.abs(x + 0.5) / (W + 2), ny = Math.abs(y + 0.5 - cy) / (H / 2 + 1), d = Math.max(nx + ny * 0.45, ny);
    if (d > 1) continue;
    const rim = d > 0.9, face = (x + y * 0.6) > 0 ? 1 : 0, sweep = Math.abs(((x - y * 0.5) / 40) - (ph * 2 - 0.5)) < 0.06;
    p.dot(x, y, rim ? C[6] : sweep ? WHITE : face ? C[4] : C[5], rim ? 0.95 : sweep ? 0.75 : 0.32);
  }
  for (const [x0, y0, x1, y1] of [[-W + 3, -H * 0.7, 2, -H * 0.4], [2, -H * 0.4, W - 4, -H * 0.62], [2, -H * 0.4, -4, -6], [-6, -H + 6, -W + 3, -H * 0.7]]) p.line(x0, y0, x1, y1, C[7], 0.55);   // 결정 면
  for (const [x, h, l] of [[-W - 1, 12, -3], [-W + 6, 8, -1], [W - 5, 10, 2], [W + 1, 13, 3]]) crystal(p, x, 0, h, 6, l, [C[1], C[2], C[3], C[4], C[5], C[6], C[7]]);
  sparkle(p, -W * 0.4, -H * 0.78, 2 + 2 * Math.abs(Math.sin(ph * TAU)), WHITE, C[6], 0.8);
}
