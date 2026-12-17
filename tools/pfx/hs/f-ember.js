// 불티 탄 (반복): 하얗게 달아오른 씨앗 + 주황 테두리, 뒤로 나선 불꽃 꼬리. +x 방향. (불구렁이 되돌아온 공격 · 화염죄수 돌진 불티 공용)
import { TAU, cycle } from "../../core/index.js";
import { LAVA, OUT } from "./_lavapal.js";
const D = 0.3;
export const meta = { name: "HS fire ember", desc: "불티 탄", tags: ["hs"], size: [30, 18], origin: [20, 9], duration: D, loop: true, fps: 20, bg: "ground", options: {} };
export function draw(p, t) {
  const ph = t / D;
  for (let i = 0; i < 16; i++) { const u = i / 16, x = -3 - u * 14, s = Math.sin(u * 8 - ph * TAU) * 2.4 * u; p.dot(x, s, u < 0.3 ? LAVA[6] : LAVA[4], 1 - u); p.dot(x, -s, u < 0.3 ? LAVA[5] : LAVA[3], 0.8 * (1 - u)); }
  p.glow(0, 0, 9, LAVA[5], 0.45);
  p.circle(0, 0, 5, OUT); p.circle(0, 0, 4.2, LAVA[3]); p.circle(0.5, 0, 3.2, LAVA[5]); p.circle(0.8, -0.3, 2, LAVA[7]);
  cycle(t, D, 4, 8, 0.25, (age, life, r) => { const q = age / life; p.dot(-4 - q * 12, r.range(-5, 5) * q, LAVA[7], 1 - q); });
}
