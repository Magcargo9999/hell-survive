// 달군 쇠사슬 고리 (정지 4칸): 0 정면 고리 · 1 옆 고리 · 2 달아오른 정면 · 3 달아오른 옆. +x 방향으로 이어진다. 원점 = 고리 가운데
import { ROCK, LAVA, OUT } from "./_lavapal.js";
const D = 1.0;
export const meta = { name: "HS convict chain link", desc: "쇠사슬 고리", tags: ["hs"], size: [16, 12], origin: [8, 6], duration: D, loop: true, fps: 4, bg: "ground", options: {} };
export function draw(p, t) {
  const v = Math.floor(t * 4 + 1e-6) % 4, hot = v >= 2, side = v % 2 === 1;
  const C0 = hot ? LAVA[3] : ROCK[3], C1 = hot ? LAVA[5] : ROCK[5], C2 = hot ? LAVA[7] : ROCK[6];
  if (!side) {
    for (let y = -4; y <= 4; y++) for (let x = -6; x <= 6; x++) { const e = (x / 6) ** 2 + (y / 4) ** 2, i = (x / 3.6) ** 2 + (y / 1.6) ** 2; if (e > 1 || i < 1) continue; p.px(x, y, e > 0.78 ? OUT : y < 0 ? C1 : C0); }
    p.dot(-3, -3, C2); p.dot(-2, -3, C2); p.dot(3, 2, C1);
  } else {
    for (let x = -6; x <= 6; x++) for (let y = -2; y <= 2; y++) { const edge = Math.abs(y) === 2 || Math.abs(x) === 6; p.px(x, y, edge ? OUT : y < 0 ? C1 : C0); }
    for (let x = -4; x <= 3; x++) p.dot(x, -1, C2, 0.7);
  }
}
