// 튕겨 나옴 (한 번): 올라탄 기둥이 끊기는 순간 — 흰 섬광, 굵은 라벤더 충격 고리, 균사 덩이·산호 갓 조각이 튀고, 끊긴 청록 신경이 휘며 날아간다. 원점 = 몸 가운데
import { TAU, WHITE, Rng, clamp, ease, smooth, flare } from "../../core/index.js";
import { L, C, R, puff, SP, SPR, OUT } from "./_mgpal.js";
const D = 0.6;
export const meta = { name: "HS mgn eject", desc: "만균 튕겨 나옴", tags: ["hs"], size: [140, 140], origin: [70, 70], duration: D, loop: false, fps: 20, bg: "ground", options: {} };
export function draw(p, t) {
  const u = clamp(t / 0.42), k = 1 - smooth(0.35, 1, t / D), G = new Rng(17);
  if (t < 0.12) { const q = t / 0.12; flare(p, 0, 0, 36 * (1 - q), 1, ["#7d6a9a", "#c5b2da", "#eae5f2", "#ffffff"]); p.glow(0, 0, 44, L[6], 0.85 * (1 - q)); p.circle(0, 0, 10 * (1 - q), WHITE); }
  const rr = 10 + 46 * ease.outCubic(u), th = Math.max(1, 5 * (1 - u));
  p.ring(0, 0, rr + 1, th + 2, OUT, k * 0.8); p.ring(0, 0, rr, th, L[4], k); p.ring(0, 0, rr - th * 0.5, Math.max(1, th * 0.4), L[6], k);   // 충격 고리
  for (let b = 0; b < 5; b++) {   // 끊긴 신경 가닥
    let a = (b / 5) * TAU + 0.4, x = 0, y = 0; const n = Math.floor(2 + 7 * u);
    for (let s = 0; s < n; s++) { a += G.range(-0.45, 0.45); const nx = x + Math.cos(a) * 5.5, ny = y + Math.sin(a) * 5.5; p.line(x, y + 1, nx, ny + 1, C[1], k); p.line(x, y, nx, ny, s < n - 2 ? C[3] : C[6], k); x = nx; y = ny; }
  }
  for (let i = 0; i < 12; i++) { const a = G.range(0, TAU), v = G.range(36, 62), q = ease.outQuad(u); puff(p, Math.cos(a) * v * q, Math.sin(a) * v * q + 26 * q * q, G.range(1.8, 3.2), i % 3 ? SP : SPR, k); }   // 파편
}
