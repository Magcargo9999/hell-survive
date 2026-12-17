// 불구렁이 균열 예고 (한 번 · 이어 붙이는 타일): 바닥에 가는 금이 가고, 금 사이로 하얀 용암 빛이 새며 점점 벌어진다. 가로 32px 주기.
import { TAU, cycle } from "../../core/index.js";
import { ROCK, LAVA, OUT } from "./_lavapal.js";
const D = 0.6, T = 32;
export const meta = { name: "HS snake crack", desc: "불구렁이 균열 예고", tags: ["hs"], size: [T, 34], origin: [0, 17], duration: D, loop: false, fps: 20, bg: "ground", options: {} };
const S = (x, k, ph = 0) => Math.sin(TAU * k * x / T + ph);
export function draw(p, t) {
  const q = Math.min(1, t / D), hw = 0.4 + 5.2 * Math.pow(q, 1.4);
  for (let x = 0; x < T; x++) {
    const y0 = 2.2 * S(x, 2, 0.7) + 1.3 * S(x, 3, 2.1), w = hw * (0.75 + 0.25 * S(x, 1, 0.3));
    for (let y = Math.floor(y0 - w - 3); y <= Math.ceil(y0 + w + 3); y++) {
      const d = Math.abs(y - y0) - w;
      if (d > 2.5) continue;
      if (d > 0.5) { p.dot(x, y, ROCK[1], 0.55 * Math.min(1, q * 2)); continue; }   // 금 둘레 그을음
      if (d > -0.6) { p.px(x, y, w > 1.4 ? OUT : LAVA[3]); continue; }
      const e = (Math.abs(y - y0)) / Math.max(0.5, w);
      p.px(x, y, e < 0.35 ? LAVA[7] : e < 0.7 ? LAVA[6] : LAVA[4]);
    }
  }
  cycle(t, D, 8, 3, 0.25, (age, life, r) => { if (q < 0.35) return; const u = age / life, x = r.range(1, T - 1); p.dot(x + r.range(-3, 3) * u, -u * r.range(6, 14), u < 0.5 ? LAVA[7] : LAVA[5], 1 - u); });
}
