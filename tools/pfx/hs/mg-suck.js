// 흡입 (반복): 다섯 나선 팔을 따라 포자 덩이와 신경 불티가 어머니 품으로 빨려 든다 — 바깥은 흐리고 안으로 갈수록 크고 밝다. 원점 = 어머니 발밑 (바닥 원근 0.5, 반지름 130)
import { TAU, WHITE, Rng } from "../../core/index.js";
import { L, C, R, puff, SP, SPR, SPC } from "./_mgpal.js";
const D = 0.8, RAD = 130, SY = 0.5;
export const meta = { name: "HS mgn suck", desc: "만균 흡입", tags: ["hs"], size: [290, 160], origin: [145, 84], duration: D, loop: true, fps: 20, bg: "ground", options: {} };
export function draw(p, t) {
  const ph = t / D, G = new Rng(13), pts = [];
  for (let i = 0; i < 46; i++) {
    const arm = i % 5, sp = G.range(0.85, 1.15), q = ((ph * sp + G.next()) % 1), r = RAD * (1 - q) ** 1.25 + 10, a = arm * (TAU / 5) + (1 - q) * 2.6 + G.range(-0.15, 0.15);
    pts.push({ x: Math.cos(a) * r, y: Math.sin(a) * r * SY, q, a, r, K: i % 7 === 0 ? SPC : i % 3 === 0 ? SPR : SP });
  }
  pts.sort((a, b) => a.y - b.y);
  for (const s of pts) {
    const al = Math.min(1, s.q * 2.5) * (s.q > 0.9 ? (1 - s.q) / 0.1 : 1);
    for (let j = 1; j <= 3; j++) { const b = s.a + j * 0.07, rr = s.r + j * 5; p.dot(Math.cos(b) * rr, Math.sin(b) * rr * SY, s.K[1], al * (0.6 - j * 0.15)); }   // 흐르는 꼬리
    puff(p, s.x, s.y, 1 + s.q * 2.2, s.K, al);
  }
  p.glow(0, -6, 30, C[4], 0.35 + 0.1 * Math.sin(ph * TAU * 2));
}
