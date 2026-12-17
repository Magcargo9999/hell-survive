// 불구렁이 땅속 이동 (반복): 현무암 바닥이 불룩 솟아 갈라지고, 금 사이로 용암 빛이 맥박치며, 바위 조각과 불티가 튄다. 원점 = 땅 위 가운데
import { TAU, cycle } from "../../core/index.js";
import { ROCK, LAVA, OUT, rock } from "./_lavapal.js";
const D = 0.6;
export const meta = { name: "HS snake mound", desc: "불구렁이 땅속 이동", tags: ["hs"], size: [96, 60], origin: [48, 40], duration: D, loop: true, fps: 15, bg: "ground", options: {} };
const hsh = (x, y) => { const v = Math.sin(x * 12.9898 + y * 78.233) * 43758.5453; return v - Math.floor(v); };
export function draw(p, t) {
  const ph = (t / D) * TAU, pu = 0.5 + 0.5 * Math.sin(ph * 2);
  for (let y = -14; y <= 12; y++) for (let x = -40; x <= 40; x++) {   // 그을린 바닥 + 불룩한 현무암 더미
    const e = (x / 40) ** 2 + (y / 12) ** 2; if (e > 1.15) continue;
    if (e > 1) { if (hsh(x, y) < 0.6) p.dot(x, y, ROCK[1], 0.7); continue; }
    const h = (1 - e) * (13 + 2 * Math.sin(ph + x * 0.2)), yy = y - h * 0.75, k = hsh(Math.round(x / 3), Math.round(yy / 3));
    const sh = -x * 0.03 - y * 0.07 + h * 0.07;
    p.px(x, yy, e > 0.9 ? OUT : sh > 0.95 ? ROCK[6] : sh > 0.55 ? (k > 0.5 ? ROCK[5] : ROCK[4]) : sh > 0.1 ? ROCK[3] : ROCK[2]);
  }
  const crk = [[-26, -8, -19, -13, -12, -9, -8, -13], [-4, -15, 2, -10, 7, -14, 12, -9], [15, -10, 21, -13, 27, -7]];   // 용암이 새는 금
  for (const c of crk) for (let i = 0; i + 3 < c.length; i += 2) { p.line(c[i], c[i + 1] + 1, c[i + 2], c[i + 3] + 1, OUT); p.line(c[i], c[i + 1] - 1, c[i + 2], c[i + 3] - 1, LAVA[3]); p.line(c[i], c[i + 1], c[i + 2], c[i + 3], LAVA[5 + Math.round(pu * 2)]); }
  p.glow(0, -10, 30, LAVA[4], 0.28 + 0.18 * pu);
  for (const [cx, cy] of [[-19, -13], [2, -10], [21, -13]]) p.dot(cx, cy, LAVA[7], pu);
  cycle(t, D, 9, 5, 0.45, (age, life, r) => {   // 튀는 바위 조각
    const q = age / life, x = r.range(-30, 30), vx = r.range(-22, 22);
    rock(p, x + vx * q, -10 - r.range(10, 22) * q + 40 * q * q, r.range(1, 2.2), 1 - q * 0.4, 0.6);
  });
  cycle(t, D, 7, 9, 0.5, (age, life, r) => { const q = age / life, x = r.range(-20, 20); p.dot(x + Math.sin(q * 8 + x) * 2, -12 - q * r.range(14, 28), q < 0.4 ? LAVA[7] : LAVA[5], 1 - q); });
}
