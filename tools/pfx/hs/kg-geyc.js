// 산소 간헐천 물기둥 (반복): 바닥에서 솟구치는 물줄기 — 가운데 하얀 물살이 위로 흐르고, 기포가 떠오르며, 꼭대기에서 물보라가 흩어진다. 원점 = 밑동
import { TAU, cycle } from "../../core/index.js";
import { SEA, FOAM, OUT } from "./_seapal.js";
const D = 0.6, H = 92;
export const meta = { name: "HS kg geyser column", desc: "산소 간헐천 물기둥", tags: ["hs"], size: [46, H + 22], origin: [23, H + 6], duration: D, loop: true, fps: 15, bg: "ground", options: {} };
export function draw(p, t) {
  const ph = t / D;
  for (let i = 0; i < H; i++) {
    const u = i / H, hw = 12 * (1 - u * 0.55) + 2 + 1.5 * Math.sin(u * 9 - ph * TAU * 2), cx = Math.sin(u * 5 + ph * TAU) * 2 * u;
    for (let dx = -Math.ceil(hw) - 1; dx <= Math.ceil(hw) + 1; dx++) {
      const e = Math.abs(dx - cx) / hw; if (e > 1.1) continue;
      const flow = Math.sin(i * 0.45 + ph * TAU * 3 + dx * 0.3) > 0.55;
      p.px(dx, -i, e > 1 ? SEA[2] : e > 0.75 ? SEA[4] : flow ? FOAM : e < 0.3 ? SEA[7] : SEA[6]);
    }
  }
  cycle(t, D, 12, 7, 0.5, (age, life, r) => { const q = age / life, x = r.range(-10, 10) + Math.sin(q * 8) * 2, y = -q * H; const rr = r.range(1, 2.4); p.circle(x, y, rr + 0.8, SEA[3]); p.circle(x, y, rr, SEA[7]); p.px(x - 0.5, y - 0.5, FOAM); });
  cycle(t, D, 9, 11, 0.45, (age, life, r) => { const q = age / life, a = r.range(-2.6, -0.5); p.px(Math.cos(a) * 18 * q + Math.sin(q) * 2, -H + Math.sin(a) * 12 * q + 20 * q * q, q < 0.5 ? FOAM : SEA[6]); });
}
