// 영원의 온실주 꽃이 피어나는 순간 (한 번): 꽃잎 조각이 고리 모양으로 확 퍼진다. 원점 = 가운데
import { TAU } from "../../core/index.js";
import { PINK, GOLD, OUT } from "./_gardpal.js";
const D = 0.6, R = 104;
export const meta = { name: "HS grn bloom", desc: "꽃 피어남", tags: ["hs"], size: [232, 210], origin: [116, 105], duration: D, loop: false, fps: 15, bg: "ground", options: {} };
export function draw(p, t) {
  const q = t / D, d = R * (0.2 + 0.85 * q), a = 1 - q;
  for (let i = 0; i < 16; i++) {   // 날아가는 꽃잎
    const g = i * TAU / 16 + q * 0.6, x = Math.cos(g) * d, y = Math.sin(g) * d * 0.9, sa = g + q * 6;
    for (let j = -6; j <= 6; j++) for (let k = -3; k <= 3; k++) { if ((j / 6) ** 2 + (k / 3) ** 2 > 1) continue; const px = x + Math.cos(sa) * j - Math.sin(sa) * k, py = y + Math.sin(sa) * j * 0.9 + Math.cos(sa) * k; p.dot(px, py, (j / 6) ** 2 + (k / 3) ** 2 > 0.6 ? PINK[2] : k < 0 ? PINK[6] : PINK[4], a); }
  }
  for (let i = 0; i < 300; i++) { const g = i / 300 * TAU; for (let k = 0; k < 3; k++) p.dot(Math.cos(g) * (d * 0.8 - k), Math.sin(g) * (d * 0.72 - k), k === 1 ? (i % 4 ? PINK[6] : GOLD[4]) : PINK[3], a); }
}
