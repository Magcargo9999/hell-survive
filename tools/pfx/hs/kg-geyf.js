// 산소 간헐천 바닥 (반복): 바닥 구멍에서 물이 끓어 넘치는 거품 고리 — 안쪽은 맑은 물빛, 테두리 거품이 돌고, 기포가 터진다. 원점 = 가운데 (가로:세로 = 1.5:1)
import { TAU, cycle } from "../../core/index.js";
import { SEA, FOAM, OUT } from "./_seapal.js";
const D = 0.8, RX = 42, RY = 28;
export const meta = { name: "HS kg geyser floor", desc: "산소 간헐천 바닥", tags: ["hs"], size: [96, 68], origin: [48, 34], duration: D, loop: true, fps: 12, bg: "ground", options: {} };
export function draw(p, t) {
  const ph = t / D;
  for (let y = -RY - 2; y <= RY + 2; y++) for (let x = -RX - 3; x <= RX + 3; x++) {
    const a = Math.atan2(y / RY, x / RX), e = Math.sqrt((x / RX) ** 2 + (y / RY) ** 2) / (1 + 0.05 * Math.sin(a * 6 + ph * TAU)); if (e > 1.05) continue;
    if (e > 0.97) { p.px(x, y, OUT); continue; }
    const foam = e > 0.8 && Math.sin(a * 9 - ph * TAU * 2) > -0.2;
    const rip = Math.sin(e * 14 - ph * TAU * 2);
    p.px(x, y, foam ? (Math.sin(a * 9 - ph * TAU * 2) > 0.6 ? FOAM : SEA[6]) : e < 0.25 ? SEA[7] : rip > 0.55 ? SEA[6] : e < 0.6 ? SEA[5] : SEA[4]);
  }
  cycle(t, D, 10, 3, 0.5, (age, life, r) => { const q = age / life, a = r.range(0, TAU), d = r.range(0.2, 0.75); const x = Math.cos(a) * RX * d, y = Math.sin(a) * RY * d;
    if (q < 0.75) { const rr = 0.8 + q * 2.6; p.circle(x, y, rr, SEA[6]); p.px(x - rr * 0.4, y - rr * 0.4, FOAM); } else p.ring(x, y, 2 + (q - 0.75) * 12, 1, FOAM, 1 - (q - 0.75) * 4); });
}
