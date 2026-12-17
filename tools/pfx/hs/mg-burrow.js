// 균맥 천이 (반복): 땅이 불룩 솟아 갈라지고, 굵은 균사 뿌리 끝이 들쑥날쑥 고개를 내밀며, 흙 덩이가 튄다. 원점 = 땅 위 가운데
import { hex, TAU, Rng, cycle } from "../../core/index.js";
import { L, C, puff, root } from "./_mgpal.js";
const D = 0.5, DIRT = ["#1e1220", "#3a2636", "#5a3e4e", "#7a5a68", "#a08090"].map(hex);
export const meta = { name: "HS mgn burrow", desc: "만균 땅속 이동", tags: ["hs"], size: [110, 70], origin: [55, 44], duration: D, loop: true, fps: 16, bg: "ground", options: {} };
export function draw(p, t) {
  const ph = (t / D) * TAU;
  for (let y = -12; y <= 10; y++) for (let x = -34; x <= 34; x++) {   // 불룩한 흙더미 (위가 밝고 아래 테두리가 어둡다)
    const e = (x / 34) ** 2 + (y / 10) ** 2; if (e > 1) continue;
    const h = (1 - e) * (11 + 1.5 * Math.sin(ph + x * 0.25)), yy = y - h * 0.7, sh = -x * 0.04 - y * 0.08 + h * 0.08;
    p.px(x, yy, e > 0.86 ? DIRT[0] : sh > 0.9 ? DIRT[4] : sh > 0.45 ? DIRT[3] : sh > 0 ? DIRT[2] : DIRT[1]);
  }
  const crk = [[-20, -9, -14, -5, -16, 0], [-2, -11, 3, -6, 0, -1], [14, -9, 19, -5, 16, 1]];
  for (const c of crk) { p.line(c[0], c[1], c[2], c[3], DIRT[0]); p.line(c[2], c[3], c[4], c[5], DIRT[0]); p.dot(c[2], c[3] - 1, C[3], 0.5 + 0.5 * Math.sin(ph * 2)); }   // 금 + 새어 나오는 청록 빛
  for (let k = 0; k < 4; k++) {   // 뿌리 끝
    const x = -21 + k * 14, s = Math.max(0, Math.sin(ph * 1.3 + k * 2.1)), h = s * 16; if (h < 2) continue;
    const pts = []; for (let i = 0; i <= 6; i++) { const u = i / 6; pts.push([x + Math.sin(u * 2.5 + k) * 3 * u, -8 - u * h]); }
    root(p, pts, 2.6);
  }
  cycle(t, D, 8, 6, 0.4, (age, life, r) => { const q = age / life, x = r.range(-28, 28); puff(p, x + r.range(-8, 8) * q, -8 - r.range(12, 22) * q + 34 * q * q, r.range(1.2, 2.2), [DIRT[1], DIRT[2], DIRT[4], L[6]], 1 - q * 0.5); });
}
