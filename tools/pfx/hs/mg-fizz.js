// 맥동 흩어짐 (한 번): 끊긴 실 위에서 신경 불꽃이 탁 튀며 사그라든다
import { TAU, WHITE, Rng, clamp } from "../../core/index.js";
import { C } from "./_mgpal.js";
const D = 0.35;
export const meta = { name: "HS mgn fizz", desc: "만균 맥동 흩어짐", tags: ["hs"], size: [36, 36], origin: [18, 18], duration: D, loop: false, fps: 20, bg: "ground", options: {} };
export function draw(p, t) {
  const q = clamp(t / D), G = new Rng(2);
  if (q < 0.3) { p.glow(0, 0, 10, C[4], 0.6 * (1 - q / 0.3)); p.circle(0, 0, 3 * (1 - q / 0.3), WHITE); }
  for (let i = 0; i < 9; i++) { const a = G.range(0, TAU), d = 3 + q * G.range(8, 14); p.line(Math.cos(a) * (d - 3), Math.sin(a) * (d - 3), Math.cos(a) * d, Math.sin(a) * d, i % 3 ? C[4] : C[6]); }
  const r = 2 + q * 11; for (let i = 0; i < 20; i++) { const a = (i / 20) * TAU; if (G.chance(0.7)) p.dot(Math.cos(a) * r, Math.sin(a) * r, C[3], 1 - q); }
}
