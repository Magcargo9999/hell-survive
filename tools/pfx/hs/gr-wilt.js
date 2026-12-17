// 영원의 온실주 꽃 원이 시드는 (한 번): 색이 바랜 꽃잎이 말려 떨어지며 흙빛 꽃가루로 흩어진다. 원점 = 가운데
import { TAU, cycle } from "../../core/index.js";
import { PINK, VINE } from "./_gardpal.js";
const D = 0.6, R = 100;
export const meta = { name: "HS grn wilt", desc: "꽃 시듦", tags: ["hs"], size: [220, 200], origin: [110, 96], duration: D, loop: false, fps: 15, bg: "ground", options: {} };
export function draw(p, t) {
  const q = t / D;
  for (let i = 0; i < 24; i++) { const g = i * TAU / 24, d = R * (0.85 - 0.3 * q) * (0.6 + 0.4 * ((i * 7) % 5) / 5), x = Math.cos(g) * d, y = Math.sin(g) * d * 0.9 + q * q * 30;
    for (let j = -4; j <= 4; j++) for (let k = -2; k <= 2; k++) { if ((j / 4) ** 2 + (k / 2) ** 2 > 1) continue; const c = q < 0.4 ? (k < 0 ? PINK[3] : PINK[2]) : (k < 0 ? VINE[4] : VINE[3]); p.dot(x + j * Math.cos(g + 1.57) - k * Math.sin(g + 1.57), y + j * Math.sin(g + 1.57) * 0.9 + k * Math.cos(g + 1.57), c, 1 - q * 0.8); } }
  cycle(t, D, 20, 6, 0.5, (age, life, r) => { const u = age / life, g = r.range(0, TAU), d = r.range(20, R); p.dot(Math.cos(g) * d, Math.sin(g) * d * 0.9 + u * 18, VINE[4], 1 - u); });
}
