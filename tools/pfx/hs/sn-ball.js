// 화구 토사 용암 덩어리 (반복): 굳은 껍질 사이로 갈라진 용암이 돌고, 뒤로 불꼬리와 불티가 흩날린다. +x 방향으로 날아간다. 원점 = 덩어리 가운데
import { TAU, cycle } from "../../core/index.js";
import { ROCK, LAVA, OUT, flame } from "./_lavapal.js";
const D = 0.32, R = 7;
export const meta = { name: "HS magma ball", desc: "용암 덩어리", tags: ["hs"], size: [40, 24], origin: [26, 12], duration: D, loop: true, fps: 25, bg: "ground", options: {} };
export function draw(p, t) {
  const ph = t / D;
  for (let i = 0; i < 18; i++) {   // 뒤로 끌리는 불꼬리
    const u = i / 18, x = -R + 1 - u * 17, w = (R - 1.5) * (1 - u) + 0.6, wob = Math.sin(u * 9 - ph * TAU) * 1.4 * u;
    for (let y = -Math.ceil(w); y <= Math.ceil(w); y++) { const e = Math.abs(y) / w; if (e > 1) continue; if (u > 0.6 && ((x + y) & 1)) continue; p.px(x, y + wob, e < 0.35 ? (u < 0.4 ? LAVA[7] : LAVA[6]) : e < 0.7 ? (u < 0.5 ? LAVA[5] : LAVA[4]) : LAVA[3]); }
  }
  p.glow(0, 0, R + 6, LAVA[4], 0.3);
  p.circle(0, 0, R + 1, OUT);
  for (let y = -R; y <= R; y++) for (let x = -R; x <= R; x++) {   // 껍질 + 도는 금
    const d = Math.hypot(x, y); if (d > R) continue;
    const a = Math.atan2(y, x), v = Math.sin(a * 3 + ph * TAU + d * 0.6) + Math.sin(a * 5 - ph * TAU * 2 - d);
    const lit = x * 0.6 - y * 0.2 > 1;
    p.px(x, y, v > 1.1 ? (d < R * 0.5 ? LAVA[7] : LAVA[6]) : v > 0.6 ? LAVA[4] : lit ? ROCK[4] : d > R - 1.2 ? ROCK[2] : ROCK[3]);
  }
  p.dot(R - 2, -2, LAVA[7]); p.dot(R - 1, -1, LAVA[6]);
  cycle(t, D, 6, 3, 0.3, (age, life, r) => { const q = age / life; p.dot(-R - q * r.range(10, 22), r.range(-6, 6) * q + r.range(-2, 2), q < 0.5 ? LAVA[6] : LAVA[4], 1 - q); });
}
