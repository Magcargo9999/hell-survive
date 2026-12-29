// 맹독 대폭파: 달팽이를 둘러 솟는 독 왕관 + 맞는 범위까지 퍼지는 독 물결 하나 (1점 = 화면 2px)
// part: back = 몸 뒤(물결 · 뒤쪽 왕관) / front = 몸 앞(앞쪽 낮은 왕관 · 방울) / pop = 독 자국 하나가 터짐
import { Particles, P, Rng, hex, clamp } from "../../core/index.js"; import { vn } from "./_hq.js";
const VK = ["#1a0634", "#470f8c", "#8424d6", "#bb48ff", "#e694ff", "#ffffff"].map(hex), TAU = Math.PI * 2;
export const meta = { name: "VB boom", desc: "맹독 대폭파", tags: ["hs"], size: [400, 400], origin: [200, 200], duration: 0.7, loop: false, fps: 20, bg: "ground", options: { part: "back", seed: 4, R: 170 } };
const out = (u, k = 3) => 1 - Math.pow(1 - clamp(u), k);
export function crown(p, t, side, rx, ry, H, n, sd, D, K = VK) {   // 왕관: 벽은 비치고 윗선만 밝다. 가지마다 방울이 맺힌다
  const u = clamp(t / D), g = 0.55 + 0.6 * out(u, 2.4), h = H * (u < 0.24 ? out(u / 0.24, 2) : Math.pow(1 - (u - 0.24) / 0.76, 1.25)), S = new Map(); if (h < 1.5) return;
  for (let i = 0; i <= 720; i++) { const a = i / 720 * Math.PI + (side < 0 ? Math.PI : 0), z = a * n / TAU + sd, c = Math.floor(z), f = Math.abs(z - c - 0.5) * 2, v = 0.72 + 0.5 * vn(c * 3.1, sd, 4), w = h * (0.3 + 0.7 * Math.pow(1 - f, 2.1) * v), bx = Math.cos(a) * rx * g, by = Math.sin(a) * ry * g;
    for (let y = 0; y <= w; y++) { const q = y / Math.max(1, h), X = Math.round(bx + Math.cos(a) * q * q * 13), Y = Math.round(by - y), k = X + Y * 1000, l = w - y < 1.3 ? 3 : f > 0.93 && y < w * 0.9 ? 1.5 : w - y < 3 ? 2 : 1; if (l > (S.get(k)?.[2] || 0)) S.set(k, [X, Y, l, y / w]); } }
  for (const [X, Y, l, q] of S.values()) { if (l === 3) p.px(X, Y, u < 0.45 ? K[5] : K[4]); else if (l === 2) p.blend(X, Y, K[4], 0.8); else if (l === 1.5) p.blend(X, Y, K[3], 0.7); else p.blend(X, Y, K[2], 0.2 + 0.35 * q); if (l === 3 && (X + Y) % 3 === 0) p.glow(X, Y, 6, K[3], 0.1); }
  for (let c = 0; c < n; c++) { const a = (c + 0.5 - sd % 1) / n * TAU; if ((Math.sin(a) < 0) !== (side < 0)) continue; const v = 0.72 + 0.5 * vn(Math.floor(a * n / TAU + sd) * 3.1, sd, 4), lift = u > 0.3 ? (u - 0.3) * 26 - (u - 0.3) ** 2 * 60 : 0, x = Math.round(Math.cos(a) * (rx * g + 13 + (u > 0.3 ? (u - 0.3) * 30 : 0))), y = Math.round(Math.sin(a) * ry * g - h * v - 3 - Math.max(-30, lift)), r = 2.6 * (1 - u * 0.7); if (r < 0.9) continue; p.disc(x, y, r, K[3], 1); p.px(x - 1, y - 1, K[5]); p.px(x, y - 1, K[4]); }
}
export function create(o) { const K = VK, R = new Rng(o.seed), ps = new Particles({ rng: R, ground: () => 60, sparks: [K[5], K[4], K[3], K[2]] }); let t = 0;
  if (o.part === "front") for (let i = 0; i < 22; i++) { const a = R.range(0, TAU), s = R.range(80, 230); ps.spawn(P.SPARK, Math.cos(a) * 26, 8 + Math.sin(a) * 9, Math.cos(a) * s, Math.sin(a) * s * 0.5 - R.range(60, 190), R.range(0.25, 0.55)); }
  if (o.part === "pop") for (let i = 0; i < 9; i++) { const a = R.range(0, TAU); ps.spawn(P.SPARK, 0, 0, Math.cos(a) * R.range(40, 110), -R.range(40, 130), R.range(0.18, 0.4)); }
  return { update(dt) { t += dt; ps.update(dt); }, draw(p) {
    if (o.part === "pop") { crown(p, t + 0.03, -1, 13, 6, 17, 7, 1.3, 0.42); crown(p, t + 0.03, 1, 13, 6, 12, 7, 1.3, 0.42); if (t < 0.07) p.disc(0, -3, 7, K[5], 1); ps.draw(p); return; }
    if (o.part === "front") { crown(p, t + 0.02, 1, 50, 19, 25, 13, 2.7, 0.55); ps.draw(p); return; }
    const u = clamp(t / 0.42), r = 24 + (o.R - 24) * out(u, 2.6), fd = clamp((t - 0.3) / 0.22);   // 물결: 밝은 앞선 + 뒤따르는 끊긴 선 + 앞으로 튀는 혀
    if (fd < 1) { const n = Math.round(r * 7); for (let i = 0; i < n; i++) { const a = i / n * TAU, c = Math.cos(a), s = Math.sin(a), j = vn(a * 14, 3, 5), k = 1 - fd, T = (2 + 8 * Math.pow(j, 2.2)) * (1 - u * 0.45);
        if (fd > 0 && vn(a * 22, 9, 2) < fd * 1.05) continue; for (let d = 0; d < T; d++) p.blend(c * (r - 2 - d), s * (r - 2 - d), d < 2 ? K[4] : d < 4 ? K[3] : K[2], k * (1 - d / T * 0.7)); p.blend(c * r, s * r, K[5], k); p.blend(c * (r - 1), s * (r - 1), K[5], k * 0.9); if (i % 9 === 0) p.glow(c * r, s * r, 7, K[3], 0.13 * k); if (r > 60 && (Math.floor(a * 26) % 3)) p.blend(c * (r * 0.8), s * (r * 0.8), K[3], k * 0.45); } }
    crown(p, t + 0.02, -1, 50, 19, 54, 13, 2.7, 0.6);
    if (t < 0.13) { const k = 1 - t / 0.13, L = 34 + 70 * out(t / 0.1); for (let i = -L; i <= L; i++) { const a = (1 - Math.abs(i) / L) * k; p.blend(i, 6, K[5], a); if (Math.abs(i) < L * 0.5) { p.blend(i, 5, K[4], a); p.blend(i, 7, K[4], a); } } for (let y = -12; y <= 12; y++) for (let x = -34; x <= 34; x++) if ((x / 34) ** 2 + (y / 12) ** 2 < k) p.blend(x, y + 6, K[5], 0.95); p.glow(0, 4, 60, K[3], 0.55 * k); } } }; }
