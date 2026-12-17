// 파도 고리 물기둥 (반복 · 고리를 따라 늘어놓는 조각): 하얀 물마루가 말려 오르는 물기둥 둘. 원점 = 밑동 가운데 (게임이 세로로 늘였다 줄인다)
import { TAU, cycle } from "../../core/index.js";
import { SEA, FOAM, OUT } from "./_seapal.js";
const D = 0.4, T = 18, H = 40;
export const meta = { name: "HS kg wave", desc: "파도 고리 물기둥", tags: ["hs"], size: [T + 6, H + 10], origin: [T / 2 + 3, H + 4], duration: D, loop: true, fps: 15, bg: "ground", options: {} };
export function draw(p, t) {
  const ph = t / D;
  for (const [cx, k] of [[-4, 0], [5, 1.7]]) {
    const h = H * (0.75 + 0.25 * Math.sin(ph * TAU + k));
    for (let i = 0; i < h; i++) { const u = i / h, hw = 5.5 * (1 - u * 0.6), x0 = cx + Math.sin(u * 4 + ph * TAU + k) * 1.5 + (u > 0.8 ? (u - 0.8) * 14 : 0);
      for (let dx = -Math.ceil(hw) - 1; dx <= Math.ceil(hw) + 1; dx++) { const e = Math.abs(dx) / hw; if (e > 1.2) continue; p.px(x0 + dx, -i, e > 1 ? SEA[2] : u > 0.82 ? FOAM : e > 0.6 ? SEA[4] : Math.sin(i * 0.5 - ph * TAU * 2 + dx) > 0.5 ? SEA[7] : SEA[6]); } }
  }
  for (let x = -T / 2 - 2; x <= T / 2 + 2; x++) { p.px(x, 1, OUT); p.px(x, 0, SEA[5]); p.px(x, -1, (x + Math.floor(ph * 18)) % 3 ? SEA[6] : FOAM); }
  cycle(t, D, 5, 9, 0.35, (age, life, r) => { const q = age / life; p.px(r.range(-8, 8) + q * 4, -H - 2 - q * 8 + 14 * q * q, FOAM); });
}
