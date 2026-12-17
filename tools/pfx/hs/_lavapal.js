// hell survive v11.06 팔열지옥 용암 팔레트 — 불구렁이·영벌의 화염죄수 도트(현무암 비늘 + 용암 틈)에 맞춤
import { hex } from "../../core/index.js";
export const ROCK = ["#0b0405", "#1a0909", "#2c120e", "#442015", "#5e2f1f", "#7c432b", "#9a5a3a"].map(hex);   // 그을린 현무암 (어두움 → 밝음)
export const LAVA = ["#320706", "#6e1108", "#ad230b", "#e04612", "#ff7419", "#ffa632", "#ffdc72", "#fff6d2"].map(hex);   // 용암 (어두움 → 하얗게 달아오름)
export const BLOOD = ["#120306", "#34070e", "#640c16", "#9c1420", "#d0242a", "#ff4a40", "#ff8a78", "#ffd0c4"].map(hex);   // 속죄의 고통 (붉은 오라)
export const OUT = hex("#0b0405");
export const WHITE = hex("#ffffff");
// 바위 덩이: K = [어두움, 중간, 밝음] · 아래쪽은 용암 빛이 비친다
export function rock(p, x, y, r, a = 1, lit = 0) {
  if (r < 0.6 || a <= 0) return;
  p.circle(x, y, r + 1, OUT, a); p.circle(x, y, r, ROCK[2], a); p.circle(x - r * 0.25, y - r * 0.3, r * 0.68, ROCK[3], a);
  if (r >= 1.6) p.dot(x - r * 0.45, y - r * 0.55, ROCK[5], a);
  if (lit > 0 && r >= 1.5) p.dot(x + r * 0.2, y + r * 0.6, LAVA[4], a * lit);
}
// 불꽃 혀 하나: 밑동(x, y)에서 위로 h, 폭 w, 흔들림 s
export function flame(p, x, y, w, h, s, a = 1) {   // 불꽃 혀: 밑동(x, y) · 폭 w · 높이 h · 흔들림 s (바깥 붉은 테 → 주황 → 노랑 → 하얀 밑동)
  if (h < 1 || a <= 0) return;
  for (let i = 0; i <= h; i++) {
    const u = i / h, hw = w * Math.pow(Math.sin(Math.PI * Math.min(1, u * 0.9 + 0.12)), 0.8) * Math.pow(1 - u, 0.35), cx = x + Math.sin(u * 4 + s) * u * w * 0.7;
    for (let dx = -Math.ceil(hw) - 1; dx <= Math.ceil(hw) + 1; dx++) {
      const e = Math.abs(dx) / Math.max(0.5, hw); if (e > 1.25) continue;
      const c = e > 1 ? LAVA[1] : u > 0.85 ? LAVA[2] : e > 0.7 ? LAVA[3] : e > 0.4 ? (u > 0.6 ? LAVA[4] : LAVA[5]) : u < 0.22 ? LAVA[7] : u < 0.5 ? LAVA[6] : LAVA[5];
      p.dot(Math.round(cx + dx), y - i, c, a);
    }
  }
}
