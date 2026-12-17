// 솟아남 흙먼지 (한 번): 땅을 뚫고 나올 때 흙 덩이가 터지고 균사 부스러기가 튄다. 원점 = 땅
import { hex, TAU, Rng, clamp, ease, smooth } from "../../core/index.js";
import { L, puff, cloud, SP } from "./_mgpal.js";
const D = 0.6, DIRT = ["#3a2636", "#5a3e4e", "#7a5a68", "#a08090"].map(hex);
export const meta = { name: "HS mgn dust", desc: "만균 흙먼지", tags: ["hs"], size: [110, 70], origin: [55, 52], duration: D, loop: false, fps: 18, bg: "ground", options: {} };
export function draw(p, t) {
  const u = clamp(t / D), k = 1 - smooth(0.5, 1, u), G = new Rng(31);
  for (let i = 0; i < 14; i++) { const a = G.range(0, TAU), d = 8 + 32 * ease.outCubic(u); cloud(p, Math.cos(a) * d, Math.sin(a) * d * 0.4 - G.range(0, 5) * u, G.range(2.6, 4.2) * (1 - u * 0.3), DIRT, k * 0.85); }   // 낮게 깔리는 먼지 덩이
  for (let i = 0; i < 12; i++) { const a = G.range(-Math.PI + 0.3, -0.3), v = G.range(22, 44), q = ease.outQuad(clamp(t / 0.5)); puff(p, Math.cos(a) * v * q, Math.sin(a) * v * q * 0.8 + 34 * q * q, G.range(1.5, 2.6), G.chance(0.3) ? SP : DIRT, k); }   // 튀는 흙 덩이
}
