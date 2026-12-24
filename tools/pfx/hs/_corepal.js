// hell survive v11.21 핵심 패시브 — 공용 팔레트 · 초승달 · 웅덩이
import { hex, Rng, TAU, clamp } from "../../core/index.js";
const K = (...a) => a.map(hex);
export const RED = K("#1a0408", "#4a0a14", "#8a1020", "#d8203a", "#ff5a5a", "#ffb0a0", "#fff0e0"), GOLD = K("#1e1004", "#5a340a", "#a8641a", "#e8a030", "#ffd25a", "#fff0a8", "#ffffff"),
  VIO = K("#0c0418", "#24103e", "#4a2478", "#7a44b8", "#b070f0", "#deb8ff", "#ffffff"), SEA = K("#04101e", "#0c2c50", "#1a5a94", "#3a94d8", "#6ac8ff", "#c0f0ff", "#ffffff"),
  ICE = K("#0a1a30", "#1c4478", "#3a80c8", "#78c0f4", "#b8ecff", "#eaffff", "#ffffff"), TEAL = K("#041414", "#0a3a3c", "#14706c", "#2ab4a8", "#6af0e0", "#d0fff4", "#ffffff"),
  ROCK = K("#120c0a", "#30221c", "#5a4234", "#8a6a50", "#b89472", "#e0c8a0", "#fff6e0"), INK = K("#030106", "#0a0414", "#180a2c", "#2e1450", "#5a2a90", "#a060e0", "#e0b8ff");
// +x로 날아가는 초승달: R 바깥 반지름 · th 두께 · half 벌어진 각
export function crescent(p, cx, R, th, half, C, ph = 0, a = 1) {
  for (let y = -R - 2; y <= R + 2; y++) for (let x = -R - 2; x <= R + 2; x++) {
    const d = Math.hypot(x, y), g = Math.abs(Math.atan2(y, x)); if (g > half) continue; const w = th * Math.pow(1 - g / half, 0.6), o = R - d; if (o < -1.4 || o > w + 1) continue;
    const u = o / Math.max(1, w); p.px(cx + x, y, o < -0.2 || o > w ? C[0] : u < 0.16 ? C[6] : u < 0.34 ? C[5] : u < 0.58 ? C[4] : u < 0.8 ? C[3] : ((x + y + Math.floor(ph * 8)) & 3) ? C[2] : C[1], a);
  }
}
export function pool(p, R, ry, C, ph, bub) {   // 납작한 웅덩이 (반복)
  for (let y = -Math.ceil(R * ry) - 1; y <= R * ry + 1; y++) for (let x = -R - 1; x <= R + 1; x++) {
    const a = Math.atan2(y / ry, x), e = R * (0.93 + 0.05 * Math.sin(a * 5 + 1) + 0.03 * Math.sin(a * 3 - ph * TAU)), d = Math.hypot(x, y / ry); if (d > e) continue;
    const rp = Math.sin(d * 0.42 - ph * TAU + Math.sin(a * 3) * 0.9); p.px(x, y, d > e - 1.8 ? C[0] : d > e - 4 ? C[4] : rp > 0.9 ? C[5] : rp > 0.55 ? C[3] : C[2], d > e - 4 ? 1 : 0.86);
  }
  const G = new Rng(5); for (let i = 0; i < bub; i++) { const a = G.range(0, TAU), d = G.range(0.1, 0.75) * R, q = (ph + G.range(0, 1)) % 1, r = 1 + q * 2.4, x = Math.cos(a) * d, y = Math.sin(a) * d * ry; p.circle(x, y, r, C[4]); p.px(x - 1, y - 1, C[6]); }
}
export function rays(p, n, seed, r0, r1, w, C, a = 1) { const G = new Rng(seed); for (let i = 0; i < n; i++) { const g = (i + G.range(-0.3, 0.3)) / n * TAU, k = G.range(0.7, 1.1), x0 = Math.cos(g) * r0, y0 = Math.sin(g) * r0, x1 = Math.cos(g) * r1 * k, y1 = Math.sin(g) * r1 * k, m = Math.max(2, Math.ceil(Math.hypot(x1 - x0, y1 - y0))); for (let j = 0; j <= m; j++) { const u = j / m, ww = w * Math.sin(Math.PI * clamp(0.1 + u * 0.9)); p.circle(x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, ww + 1, C[1], a); } for (let j = 0; j <= m; j++) { const u = j / m, ww = w * Math.sin(Math.PI * clamp(0.1 + u * 0.9)); p.circle(x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, ww * 0.8, u > 0.6 ? C[4] : C[5], a); } } }
export function ringp(p, r, w, C, ry = 1, a = 1) { if (r < 1) return; const n = Math.ceil(r * 7); for (let i = 0; i < n; i++) { const g = i / n * TAU; for (let k = 0; k < w; k++) p.px(Math.cos(g) * (r - k), Math.sin(g) * (r - k) * ry, k === 0 ? C[6] : k < w * 0.4 ? C[5] : k < w * 0.7 ? C[4] : C[2], a); } }
