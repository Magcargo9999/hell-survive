// 불구렁이 불길의 환영 포위 (반복 · 고리를 따라 늘어놓는 조각): 용암 띠 위로 불꽃 혀 셋이 엇갈려 치솟는다. 원점 = 띠 가운데 아래
import { TAU, cycle } from "../../core/index.js";
import { ROCK, LAVA, OUT, flame } from "./_lavapal.js";
const D = 0.5, T = 16;
export const meta = { name: "HS snake wall", desc: "불구렁이 포위 불길", tags: ["hs"], size: [T + 4, 44], origin: [T / 2, 38], duration: D, loop: true, fps: 16, bg: "ground", options: {} };
export function draw(p, t) {
  const ph = (t / D) * TAU;
  for (let x = -T / 2 - 1; x <= T / 2 + 1; x++) for (let y = -3; y <= 3; y++) {   // 용암 띠 (아래는 그을린 현무암)
    const c = y === 3 ? OUT : y === 2 ? ROCK[2] : y === -3 ? LAVA[3] : Math.abs(y) <= 0 ? LAVA[7] : y < 0 ? LAVA[5] : LAVA[4];
    p.px(x, y, c);
  }
  const F = [[-5, 0, 1.0], [0.5, 2.1, 1.25], [5.5, 4.2, 0.9]];
  for (const [fx, s, k] of F) {
    const h = (15 + 7 * Math.sin(ph * 2 + s)) * k, w = 3.6 + 0.7 * Math.sin(ph + s);
    flame(p, fx, -2, w, h, ph * 2 + s);
  }
  cycle(t, D, 5, 4, 0.4, (age, life, r) => { const q = age / life, x = r.range(-7, 7); p.dot(x + Math.sin(q * 7 + x) * 1.5, -16 - q * r.range(10, 18), q < 0.5 ? LAVA[6] : LAVA[4], 1 - q); });
}
