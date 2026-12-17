// 방출 (한 번): 품에 모은 포자가 터져 나간다 — 청록 섬광, 산호 포자 덩이가 바닥 고리로 부풀며 퍼지고, 라벤더 균사 먼지가 뒤따른다. 원점 = 어머니 발밑
import { TAU, WHITE, Rng, clamp, ease, smooth, flare } from "../../core/index.js";
import { L, C, R, puff, cloud, SP, SPR } from "./_mgpal.js";
const D = 0.75;
export const meta = { name: "HS mgn release", desc: "만균 방출", tags: ["hs"], size: [200, 140], origin: [100, 84], duration: D, loop: false, fps: 20, bg: "ground", options: {} };
export function draw(p, t) {
  const u = clamp(t / 0.55), r = 10 + 78 * ease.outCubic(u), k = 1 - smooth(0.45, 1, t / D), G = new Rng(9);
  if (t < 0.14) { const q = t / 0.14; flare(p, 0, -34, 30 * (1 - q), 1, ["#127a8f", "#42e8ff", "#a8f6ff", "#ffffff"]); p.glow(0, -26, 44, C[5], 0.75 * (1 - q)); }
  for (let i = 0; i < 30; i++) {   // 바깥 테: 산호 포자 덩이 (뒤쪽 먼저)
    const a = (i / 30) * TAU + G.range(-0.08, 0.08), d = r * G.range(0.92, 1.04), lift = G.range(2, 10) * Math.sin(u * Math.PI);
    cloud(p, Math.cos(a) * d, Math.sin(a) * d * 0.5 - lift, G.range(2.6, 4) * (1.1 - u * 0.4), i % 5 ? SPR : [R[4], R[5], R[6], WHITE], k);
  }
  for (let i = 0; i < 22; i++) { const a = G.range(0, TAU), d = r * G.range(0.45, 0.8); cloud(p, Math.cos(a) * d, Math.sin(a) * d * 0.5 - G.range(0, 14) * u, G.range(1.8, 2.8), SP, k * 0.85); }   // 안쪽 균사 먼지
  for (let i = 0; i < 8; i++) { const a = (i / 8) * TAU + 0.3; p.line(Math.cos(a) * r * 0.55, Math.sin(a) * r * 0.27, Math.cos(a) * r * 0.85, Math.sin(a) * r * 0.42, C[4], k * 0.7); }   // 청록 신경 줄
}
