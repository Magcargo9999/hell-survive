// 기둥 충전 (반복): 기둥 둘레를 감고 오르는 신경 줄기 셋(가지 쳐 갈라짐) — 빛 덩이가 위로 달리고, 꼭대기에 청록 불꽃이 맺힌다. 원점 = 기둥 밑동, 높이 58
import { TAU, WHITE, Rng, cycle, sparkle } from "../../core/index.js";
import { L, C, puff, SPC } from "./_mgpal.js";
const D = 0.6, HT = 58;
export const meta = { name: "HS mgn charge", desc: "만균 기둥 충전", tags: ["hs"], size: [64, 90], origin: [32, 80], duration: D, loop: true, fps: 20, bg: "ground", options: {} };
const V = [0, 1, 2].map(k => { const pts = []; for (let i = 0; i <= 29; i++) { const u = i / 29, a = u * 5.2 + k * 2.09; pts.push([Math.cos(a) * (9 - u * 3), -u * HT + Math.sin(a) * 2.5, Math.sin(a) > 0]); } return pts; });   // 기둥을 감는 나선 (앞·뒤)
export function draw(p, t) {
  const ph = t / D;
  p.glow(0, -HT * 0.55, 28, C[3], 0.25 + 0.12 * Math.sin(ph * TAU * 2));
  for (const back of [true, false]) V.forEach((pts, k) => {
    for (let i = 1; i < pts.length; i++) if (pts[i][2] !== back) { p.line(pts[i - 1][0], pts[i - 1][1] + 1, pts[i][0], pts[i][1] + 1, C[0], back ? 0.4 : 0.9); p.line(pts[i - 1][0], pts[i - 1][1], pts[i][0], pts[i][1], back ? C[2] : C[3], back ? 0.5 : 1); }
    if (!back) { const hi = Math.floor(((ph * 1.5 + k / 3) % 1) * pts.length); for (let j = 0; j < 5; j++) { const q = pts[hi - j]; if (q && !q[2]) puff(p, q[0], q[1], j ? 1.6 - j * 0.25 : 2.2, SPC, 1 - j * 0.18); } }
  });
  cycle(t, D, 9, 9, 0.45, (age, life, r) => { const q = age / life, a = r.range(0, TAU), x = Math.cos(a) * r.range(8, 15), y = -r.range(8, HT) - q * 16; p.dot(x, y, r.chance(0.4) ? C[6] : C[4], 1 - q); p.dot(x, y + 1, C[2], (1 - q) * 0.6); });
  sparkle(p, 0, -HT - 3, 3 + 2 * Math.sin(ph * TAU * 2), C[4], C[6], 0.5);
}
