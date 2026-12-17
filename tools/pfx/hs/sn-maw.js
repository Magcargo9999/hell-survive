// 용광로의 아가리 빛 (반복): 하얗게 달아오른 속 → 소용돌이치며 빨려 드는 불길 갈래 → 바깥 불티가 안으로 끌려 든다. (불구렁이 입 · 화염죄수 머리 구속구 공용)
import { TAU, cycle } from "../../core/index.js";
import { LAVA } from "./_lavapal.js";
const D = 0.5;
export const meta = { name: "HS furnace maw", desc: "용광로 빛", tags: ["hs"], size: [70, 70], origin: [35, 35], duration: D, loop: true, fps: 16, bg: "ground", options: {} };
export function draw(p, t) {
  const ph = t / D, pu = 0.5 + 0.5 * Math.sin(ph * TAU * 2);
  p.glow(0, 0, 30, LAVA[4], 0.35 + 0.15 * pu);
  for (let arm = 0; arm < 5; arm++) for (let i = 0; i < 30; i++) {   // 안으로 감겨 드는 불길 갈래
    const u = i / 30, a = arm / 5 * TAU - ph * TAU + u * 2.4, r = 24 * (1 - u) + 5;
    const c = u > 0.75 ? LAVA[7] : u > 0.5 ? LAVA[6] : u > 0.25 ? LAVA[5] : LAVA[4];
    const X = Math.cos(a) * r, Y = Math.sin(a) * r; p.px(X, Y, c); p.px(X + 1, Y, c); p.px(X, Y + 1, u > 0.4 ? c : LAVA[3]);
  }
  for (let k = 0; k < 16; k++) { const a = k / 16 * TAU + ph * TAU * 0.5, h = 4 + 3 * Math.sin(ph * TAU * 2 + k * 2.3); for (let i = 0; i < h; i++) p.px(Math.cos(a) * (26 + i), Math.sin(a) * (26 + i), i < h * 0.4 ? LAVA[5] : LAVA[3]); }
  p.circle(0, 0, 8 + pu * 1.5, LAVA[4]); p.circle(0, 0, 7 + pu * 1.5, LAVA[5]); p.circle(0, 0, 5 + pu, LAVA[6]); p.circle(0, 0, 3, LAVA[7]);
  cycle(t, D, 12, 7, 0.4, (age, life, r) => { const q = age / life, a = r.range(0, TAU) + q * 1.4, d = 32 * (1 - q * q); p.dot(Math.cos(a) * d, Math.sin(a) * d, q > 0.6 ? LAVA[7] : LAVA[5], 0.4 + 0.6 * q); });
}
