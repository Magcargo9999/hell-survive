// 균사 기둥 붕괴 (한 번): 끊긴 신경이 번쩍 → 기둥이 위에서부터 굵은 균사 덩이로 무너져 쏟아지고, 산호 갓 조각이 튕기며, 포자 먼지 덩이가 바닥을 따라 부풀어 번진다. 원점 = 밑동
import { TAU, WHITE, Rng, clamp, ease, smooth } from "../../core/index.js";
import { L, C, R, puff, cloud, SP, SPR } from "./_mgpal.js";
const D = 0.95;
export const meta = { name: "HS mgn crumble", desc: "만균 기둥 붕괴", tags: ["hs"], size: [150, 120], origin: [75, 92], duration: D, loop: false, fps: 20, bg: "ground", options: {} };
export function draw(p, t) {
  const k = 1 - smooth(0.62, 1, t / D), G = new Rng(4);
  if (t < 0.15) { const q = t / 0.15; p.glow(0, -34, 34, C[4], 0.7 * (1 - q)); for (let i = 0; i < 7; i++) { const a = -Math.PI / 2 + (i - 3) * 0.42; p.line(0, -34, Math.cos(a) * 26 * (0.5 + q), -34 + Math.sin(a) * 26 * (0.5 + q), i % 2 ? C[4] : WHITE, 1 - q); } }
  for (let i = 0; i < 18; i++) {   // 포자 먼지 덩이 (바닥 타원으로 부풀며 번짐, 뒤쪽부터)
    const a = G.range(0, TAU), d = G.range(12, 62) * ease.outCubic(clamp((t - 0.05) / 0.6)), r = G.range(2.5, 5.5) * (0.6 + 0.6 * clamp(t / 0.5)), lift = G.range(0, 12) * clamp(t / D);
    cloud(p, Math.cos(a) * d, Math.sin(a) * d * 0.42 - lift - 2, r * 1.1, G.chance(0.3) ? [L[2], L[3], L[5], L[6]] : SP, k * 0.9);
  }
  for (let i = 0; i < 16; i++) {   // 무너지는 굵은 균사 덩이 (기둥 높이에서 떨어져 튕김)
    const y0 = -G.range(10, 62), vx = G.range(-60, 60), up = G.range(15, 45), dl = (-y0 / 62) * 0.14, q = clamp((t - dl) / 0.62);
    if (q <= 0) continue;
    const gy = G.range(-4, 8), y = Math.min(gy, y0 - up * q + 170 * q * q), x = vx * ease.outQuad(q);
    cloud(p, x, y, G.range(2, 3.4), SP, k);
  }
  for (let i = 0; i < 6; i++) {   // 산호 갓 조각 (반달 모양, 튕김)
    const a = G.range(-2.7, -0.45), v = G.range(45, 85), q = clamp(t / 0.75), bounce = Math.abs(Math.sin(q * Math.PI * 1.6)) * (1 - q);
    const x = Math.cos(a) * v * q * 1.2, y = -60 * (1 - ease.outCubic(q)) * 0.55 - bounce * 24 + 3;
    p.ellipse(x, y, 5, 3, L[1], k); p.ellipse(x, y - 0.5, 4, 2, R[3], k); p.dot(x - 2, y - 1.5, R[6], k); p.line(x - 3, y + 1, x + 3, y + 1, L[5], k);
  }
}
