// 스켈레톤 마왕 참격파 (반복): 분홍 영혼불 초승달 — 앞날은 하얗게, 뒤로 갈수록 붉은 불꽃이 갈라져 흩날린다. +x 방향으로 날아간다. 원점 = 초승달 가운데
import { TAU, cycle } from "../../core/index.js";
import { SOUL, OUT } from "./_holypal.js";
const D = 0.3, R = 40;
export const meta = { name: "HS skel slash wave", desc: "참격파", tags: ["hs"], size: [70, 96], origin: [44, 48], duration: D, loop: true, fps: 20, bg: "ground", options: {} };
export function draw(p, t) {
  const ph = t / D;
  for (let i = -46; i <= 46; i++) {
    const g = i / 46 * 1.05, w = 9 * Math.cos(g * 1.4) + 1, cx = Math.cos(g) * R - R, cy = Math.sin(g) * R;
    for (let k = 0; k <= Math.ceil(w); k++) {
      const x = cx - k + Math.round(Math.sin(i * 0.7 + ph * TAU * 2) * (k / w) * 2), y = cy, e = k / w;
      p.px(x, y, k === Math.ceil(w) ? SOUL[2] : e < 0.15 ? SOUL[7] : e < 0.35 ? SOUL[6] : e < 0.6 ? SOUL[5] : e < 0.85 ? SOUL[4] : SOUL[3]);
    }
    p.px(cx + 1, cy, OUT);
  }
  cycle(t, D, 10, 5, 0.25, (age, life, r) => { const q = age / life, g = r.range(-1, 1), d = R + r.range(-4, 2); p.dot(Math.cos(g) * d - R - 10 - q * 20, Math.sin(g) * d, q < 0.4 ? SOUL[6] : SOUL[4], 1 - q); });
}
