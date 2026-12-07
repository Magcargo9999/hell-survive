// hell survive v10.89 포식자의 파도 — 맞은 적을 무는 물의 아가리 (한 번): 위·아래 턱이 닫히고 물이 튄다
import { Rng, clamp, ease, TAU, WHITE } from "../../core/index.js";
import { DEEP as C, VOID as V } from "./_fwpal.js";
const D = 0.36;
export const meta = { name: "HS fish bite", desc: "포식자의 파도 물기", tags: ["hs"], size: [70, 70], origin: [35, 35], duration: D, loop: false, fps: 25, bg: "ground", options: {} };
export function draw(p, t) {
  const c = ease.inCubic(clamp(t / 0.16)), gap = 20 * (1 - c) + 2, a = 1 - clamp((t - 0.22) / 0.14);
  for (const s of [-1, 1]) for (let x = -22; x <= 22; x++) {
    const y = s * (gap + 7 * (1 - (x / 22) ** 2));
    for (let d = 0; d < 3; d++) p.dot(x, y + s * d, d ? C[5] : WHITE, a);
    if ((x + 22) % 7 === 3) for (let i = 1; i < 6; i++) p.dot(x, y - s * i, i > 3 ? WHITE : C[6], a);   // 이빨
  }
  if (t > 0.14) { const q = (t - 0.14) / 0.22, g = new Rng(3); for (let i = 0; i < 16; i++) { const an = g.range(0, TAU), v = g.range(20, 34); p.dot(Math.cos(an) * v * q, Math.sin(an) * v * 0.75 * q, g.chance(0.4) ? WHITE : C[6], 1 - q); } }
  if (t > 0.13 && t < 0.2) p.glow(0, 0, 18, V[2], 0.6);
}
