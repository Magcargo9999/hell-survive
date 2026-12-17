// 용암 몸의 열기 (반복): 발밑 바닥이 점점이 달아오르고, 불티가 아지랑이처럼 흔들리며 피어오른다. 원점 = 발 가운데 (마왕 몸 뒤에 그린다)
import { TAU, cycle } from "../../core/index.js";
import { LAVA, ROCK } from "./_lavapal.js";
const D = 1.0;
export const meta = { name: "HS lava heat", desc: "용암 열기", tags: ["hs"], size: [140, 110], origin: [70, 90], duration: D, loop: true, fps: 12, bg: "ground", options: {} };
const hsh = (x, y) => { const v = Math.sin(x * 12.9898 + y * 78.233) * 43758.5453; return v - Math.floor(v); };
export function draw(p, t) {
  const ph = t / D;
  for (let y = -16; y <= 16; y++) for (let x = -62; x <= 62; x++) {   // 달아오른 바닥 (세 겹 띠 · 가장자리는 체크 무늬로 성기게)
    const e = (x / 62) ** 2 + (y / 16) ** 2 + 0.08 * Math.sin(TAU * ph + x * 0.12); if (e > 1) continue;
    const band = e < 0.25 ? 3 : e < 0.55 ? 2 : e < 0.8 ? 1 : 0;
    if (band === 0) continue;
    p.px(x, y, [LAVA[0], LAVA[0], LAVA[1], LAVA[2]][band]);   // 게임은 'lighter'로 더해 그린다 (어두운 색 = 약한 빛)
  }
  for (const [cx, cy, L] of [[-30, 4, 9], [8, -6, 11], [34, 3, 8], [-6, 8, 7]]) for (let i = 0; i < L; i++) p.dot(cx + i, cy + Math.round(Math.sin(i * 0.9 + cx) * 1.2), LAVA[6], 0.6 + 0.3 * Math.sin(TAU * ph * 2 + cx));   // 바닥의 달아오른 금
  cycle(t, D, 26, 13, (g) => g.range(0.6, 1.0), (age, life, r) => {   // 피어오르는 불티
    const q = age / life, x0 = r.range(-52, 52), h = r.range(40, 88), x = x0 + Math.sin(q * 6 + x0) * 3 * q;
    p.dot(x, -q * h, q < 0.3 ? LAVA[7] : q < 0.6 ? LAVA[5] : LAVA[3], 1 - q * q);
    if (q < 0.3) p.dot(x, -q * h + 1, LAVA[5], 0.6 * (1 - q));
  });
}
