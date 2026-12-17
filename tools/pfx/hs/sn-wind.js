// 탐욕의 용광로 흡입 바람줄 (한 번): 아지랑이 줄과 불티 하나가 -x 쪽(아가리)으로 빨려 든다. 원점 = 시작 자리
import { TAU } from "../../core/index.js";
import { LAVA } from "./_lavapal.js";
const D = 0.5, L = 84;
export const meta = { name: "HS snake wind", desc: "용광로 흡입 바람", tags: ["hs"], size: [L + 30, 14], origin: [L + 10, 7], duration: D, loop: false, fps: 20, bg: "ground", options: {} };
export function draw(p, t) {
  const q = t / D, hx = -q * q * L, len = 6 + 22 * q, a = Math.sin(q * Math.PI);
  for (let i = 0; i < len; i++) { const u = i / len, x = hx + i, y = Math.sin(x * 0.35 + t * 30) * 1.3 * (1 - u); if (i % 3 !== 2) { p.dot(x, y + 1, LAVA[3], a * (1 - u) * 0.7); } if (i % 3 !== 2) p.dot(x, y, u < 0.25 ? LAVA[6] : u < 0.6 ? LAVA[5] : LAVA[3], a * (1 - u)); }
  p.circle(hx, 0, 1.6, LAVA[6], a); p.dot(hx, 0, LAVA[7], a); p.dot(hx - 1, -1, LAVA[7], a);
}
