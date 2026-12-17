// 시듦 (한 번): 싹 기둥·낭종이 잿빛으로 바래 주저앉고, 재 덩이가 흔들리며 위로 흩날린다. 원점 = 밑동
import { hex, TAU, Rng, clamp, smooth } from "../../core/index.js";
import { L, puff, cloud } from "./_mgpal.js";
const D = 0.9, ASH = ["#4a4258", "#6e6680", "#9a92a8", "#c8c0d0"].map(hex);
export const meta = { name: "HS mgn wither", desc: "만균 시듦", tags: ["hs"], size: [80, 96], origin: [40, 80], duration: D, loop: false, fps: 15, bg: "ground", options: {} };
export function draw(p, t) {
  const G = new Rng(8), k = 1 - smooth(0.55, 1, t / D);
  for (let i = 0; i < 9; i++) { const a = G.range(0, TAU), d = 4 + 22 * clamp(t / 0.45); cloud(p, Math.cos(a) * d, Math.sin(a) * d * 0.4, 2.6 * (1 - t / D) + 1.2, ASH, k * 0.8); }   // 주저앉으며 퍼지는 재
  for (let i = 0; i < 18; i++) {   // 흩날리는 재 덩이
    const dl = G.range(0, 0.3), q = clamp((t - dl) / 0.55); if (q <= 0 || q >= 1) continue;
    const x = G.range(-14, 14) + Math.sin(q * 6 + i) * 6, y = -G.range(4, 30) - q * G.range(22, 44);
    puff(p, x, y, G.range(1.2, 2.6) * (1 - q * 0.5), G.chance(0.2) ? [L[3], L[4], L[6], L[7]] : ASH, 1 - q);
  }
}
