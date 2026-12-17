// 떠오름 (한 번, 2초): 바닥이 갈라져 청록 빛이 새고, 굵은 균사 뿌리가 고리로 휘어 솟았다 가라앉으며, 포자 덩이·불티가 나선으로 피어오른다. 원점 = 어머니 발밑
import { hex, TAU, WHITE, Rng, clamp, ease, smooth, cycle } from "../../core/index.js";
import { L, C, R, puff, root, SP, SPR, SPC } from "./_mgpal.js";
const D = 2.0, CRK = hex("#140c16");
export const meta = { name: "HS mgn ascend", desc: "만균 떠오름", tags: ["hs"], size: [250, 260], origin: [125, 200], duration: D, loop: false, fps: 15, bg: "ground", options: {} };
export function draw(p, t) {
  const k = 1 - smooth(1.55, 2.0, t), G = new Rng(23), cr = 20 + 84 * ease.outCubic(clamp(t / 0.6));
  for (let i = 0; i < 10; i++) { let a = (i / 10) * TAU + 0.3, x = 0, y = 0; const n = Math.floor(cr / 8); for (let s = 0; s < n; s++) { a += G.range(-0.35, 0.35); const nx = x + Math.cos(a) * 8, ny = y + Math.sin(a) * 4; p.line(x, y + 1, nx, ny + 1, C[3], 0.6 * k); p.line(x, y, nx, ny, CRK, k); x = nx; y = ny; } }   // 갈라진 금
  const R0 = [];
  for (let i = 0; i < 10; i++) {   // 솟는 뿌리 (휘어 안쪽으로 굽음)
    const a = (i / 10) * TAU + 0.15, br = 64 + (i % 2) * 12, bx = Math.cos(a) * br, by = Math.sin(a) * br * 0.5, dl = 0.1 + (i % 4) * 0.08;
    const h = 52 * Math.sin(clamp((t - dl) / 1.4) * Math.PI) * (i % 3 ? 1 : 1.25); if (h < 3) continue;
    const pts = []; for (let j = 0; j <= 9; j++) { const u = j / 9; pts.push([bx - Math.cos(a) * u * u * 18 + Math.sin(u * 3 + i) * 3, by - u * h]); }
    R0.push({ by, pts });
  }
  R0.sort((a, b) => a.by - b.by).forEach(o => root(p, o.pts, 4.2, k));
  cycle(t, 0.55, 22, 5, 0.95, (age, life, r) => {   // 나선으로 오르는 포자·불티
    const q = age / life, a = r.range(0, TAU) + q * 5, rad = 38 * (1 - q * 0.6) + r.range(-6, 6), x = Math.cos(a) * rad, y = Math.sin(a) * rad * 0.5 - q * r.range(110, 180);
    puff(p, x, y, (1 - q) * r.range(1.4, 2.8), r.chance(0.3) ? SPC : r.chance(0.5) ? SP : SPR, (1 - q) * k);
  });
  p.glow(0, -8, 40, C[4], 0.3 * k * (0.7 + 0.3 * Math.sin(t * 12))); p.glow(0, -70, 60, L[5], 0.16 * k);
}
