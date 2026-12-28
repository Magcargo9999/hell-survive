// hell survive v11.23 고해상도 도트 도구 — 받은 도트(문어 다리)와 같은 밀도(화면 1배)·같은 결로 그리기 위한 것.
// Cv = 색·투명도 도화지: solid(입체 명암) · energy(흰 심 → 진한 색 → 어두운 결) · 가시 · 돌 · 핏방울. 마지막에 flush가 색 단계·투명도 단계를 정리하고 어두운 외곽선을 두른다.
import { TAU, clamp, Rng } from "../../core/index.js";
export { TAU, clamp, Rng };
const h2 = s => [parseInt(s.slice(1, 3), 16) / 255, parseInt(s.slice(3, 5), 16) / 255, parseInt(s.slice(5, 7), 16) / 255];
const BA = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5].map(v => v / 16 - 0.47);
export function ramp(...a) { const c = a.map(h2), n = c.length - 1; return v => { v = clamp(v) * n; const i = Math.min(n - 1, v | 0), f = v - i, p = c[i], q = c[i + 1]; return [p[0] + (q[0] - p[0]) * f, p[1] + (q[1] - p[1]) * f, p[2] + (q[2] - p[2]) * f]; }; }
export const sm = (a, b, x) => { x = clamp((x - a) / (b - a)); return x * x * (3 - 2 * x); };
const hs = (x, y, s) => { let h = Math.imul((x | 0) + 1013, 374761393) ^ Math.imul((y | 0) + 7919, 668265263) ^ Math.imul((s | 0) + 331, 1274126177); h = Math.imul(h ^ (h >>> 13), 1103515245); h = Math.imul(h ^ (h >>> 15), 2246822519); return ((h ^ (h >>> 16)) >>> 0) / 4294967296; };
const mod = (a, m) => m ? ((a % m) + m) % m : a;
export function vn(x, y, s = 0, px = 0, py = 0) { const X = Math.floor(x), Y = Math.floor(y), a = x - X, b = y - Y, u = a * a * (3 - 2 * a), v = b * b * (3 - 2 * b), g = (i, j) => hs(mod(X + i, px), mod(Y + j, py), s); return (g(0, 0) * (1 - u) + g(1, 0) * u) * (1 - v) + (g(0, 1) * (1 - u) + g(1, 1) * u) * v; }
export const fb = (x, y, s = 0, px = 0, py = 0) => vn(x, y, s, px, py) * 0.55 + vn(x * 2, y * 2, s + 7, px * 2, py * 2) * 0.29 + vn(x * 4, y * 4, s + 13, px * 4, py * 4) * 0.16;
export const loopfb = (x, y, ph, r, s = 0) => fb(x + Math.cos(ph * TAU) * r, y + Math.sin(ph * TAU) * r, s);   // 끊김 없이 도는 잡음
/* --- 입체용(어두움 → 밝음) · 기운용(결 → 심) 색 --- */
export const S = {
  blood: ramp("#12020a", "#2c0410", "#560818", "#8a1020", "#bc1c28", "#e6443a", "#ff9478", "#ffe2d0"), shade: ramp("#07040f", "#130a26", "#221444", "#36226c", "#523898", "#7a5ec8", "#aa92ee", "#e4d8ff"),
  bone: ramp("#1c0e14", "#4a3034", "#86645a", "#bc9a80", "#e2c8a4", "#f8e8cc", "#fffaf0"), rock: ramp("#100a10", "#241a22", "#42303a", "#66504e", "#8e7064", "#bc9a80", "#ecd2b0"),
  ice: ramp("#0a1436", "#143066", "#285ca4", "#4a94d6", "#86c8f4", "#c4eeff", "#ffffff"), steel: ramp("#0e0c16", "#262436", "#48485e", "#74788e", "#a8aebe", "#dce2ea", "#ffffff"),
  gold: ramp("#1c0c04", "#4a2608", "#8a5012", "#c68422", "#f0b83c", "#ffe48c", "#fffbe4"), ink: ramp("#04010a", "#0c0418", "#1a0a2e", "#2e1450", "#4c2478", "#8048b4", "#c890f0"),
  water: ramp("#041430", "#0a2e62", "#1456a4", "#2688d8", "#5cbcf8", "#aee6ff", "#ffffff"), wood: ramp("#1a0c08", "#3c2012", "#684020", "#9a6a38", "#caa062", "#f0d8a0"), iron: ramp("#06050a", "#14121c", "#282632", "#444252", "#6c6c80", "#a8acc0", "#eef2ff"),
  jade: ramp("#04120f", "#0a2c28", "#14524a", "#227c70", "#40ae9e", "#86e0cc", "#e4fff4"),
};
export const E = {
  blood: ramp("#1a0210", "#4c0420", "#980a2a", "#e01c34", "#ff5a44", "#ffb48a", "#fff4e4"), violet: ramp("#0c0424", "#220c5c", "#4a20ac", "#7a44f0", "#a880ff", "#dcc8ff", "#ffffff"),
  abyss: ramp("#14001a", "#3c0452", "#7c0ca8", "#c028e4", "#ee74ff", "#ffc8ff", "#ffffff"), gold: ramp("#1e0c02", "#5c2a04", "#b0600c", "#f0a024", "#ffd25c", "#fff0b0", "#ffffff"),
  fire: ramp("#200402", "#5a1004", "#b03008", "#f46a10", "#ffb030", "#ffec90", "#ffffff"), ice: ramp("#06123a", "#0e3078", "#1e64c0", "#46a8f0", "#94dcff", "#dcf8ff", "#ffffff"),
  water: ramp("#04143c", "#083a88", "#126cd0", "#34a8f8", "#80d8ff", "#d4f6ff", "#ffffff"), teal: ramp("#021a1c", "#054446", "#0c8480", "#24c8bc", "#74f4e4", "#ccfff6", "#ffffff"),
  curse: ramp("#0a0218", "#2a0a48", "#58188c", "#9034d0", "#c070ff", "#ecc4ff", "#ffffff"),
};
export class Cv {
  constructor(x0, y0, x1, y1) { this.x0 = x0; this.y0 = y0; this.w = x1 - x0 + 1; this.h = y1 - y0 + 1; this.d = new Float32Array(this.w * this.h * 4); }
  i(x, y) { x -= this.x0; y -= this.y0; return x < 0 || y < 0 || x >= this.w || y >= this.h ? -1 : (y * this.w + x) * 4; }
  over(x, y, c, a = 1) { const i = this.i(x, y); if (i < 0 || a <= 0) return; a = Math.min(1, a); const D = this.d, k = a + D[i + 3] * (1 - a); for (let j = 0; j < 3; j++) D[i + j] = (c[j] * a + D[i + j] * D[i + 3] * (1 - a)) / k; D[i + 3] = k; }
  lit(x, y, c, k) { const i = this.i(x, y); if (i < 0 || k <= 0) return; const D = this.d, a = D[i + 3], n = Math.max(a, Math.min(1, k)); for (let j = 0; j < 3; j++) D[i + j] = a > 0.02 ? Math.min(1, D[i + j] * (a / n) + c[j] * k * (1 - D[i + j] * 0.5)) : c[j]; D[i + 3] = n; }
  each(x0, y0, x1, y1, f) { x0 = Math.max(this.x0, Math.floor(x0)); y0 = Math.max(this.y0, Math.floor(y0)); x1 = Math.min(this.x0 + this.w - 1, Math.ceil(x1)); y1 = Math.min(this.y0 + this.h - 1, Math.ceil(y1)); for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) f(x, y); }
  // 기운: f = 세기(0~1.2). 약한 곳은 어둡고 진한 결, 센 곳은 흰 심
  energy(x0, y0, x1, y1, C, f, o = {}) { const lo = o.lo === undefined ? 0.1 : o.lo; this.each(x0, y0, x1, y1, (x, y) => { let v = f(x, y); if (!(v > lo)) return; v += BA[((y & 3) << 2) | (x & 3)] * 0.05; const c = C(v), a = sm(lo, lo + 0.16, v) * (o.a || 1); if (o.under) { const i = this.i(x, y); if (this.d[i + 3] > 0.5) return; } if (v > 0.55 && !o.flat) this.lit(x, y, c, a); else this.over(x, y, c, a * (o.soft || 0.92)); }); }
  // 입체: f = 거리(안쪽이 음수). 깊이를 높이로 바꿔 왼쪽 위 빛 + 테두리 빛
  solid(x0, y0, x1, y1, f, o) {
    x0 = Math.floor(x0) - 1; y0 = Math.floor(y0) - 1; x1 = Math.ceil(x1) + 1; y1 = Math.ceil(y1) + 1; const w = x1 - x0 + 1, h = y1 - y0 + 1, H = new Float32Array(w * h), R = o.R || 8, D = new Float32Array(w * h);
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const d = f(x + x0, y + y0); D[y * w + x] = d; if (d < 0) { const q = 1 - Math.min(1, -d / R); H[y * w + x] = Math.sqrt(1 - q * q) * R + (o.tex ? o.tex(x + x0, y + y0) : 0); } }
    const L = o.light || [-0.5, -0.72, 0.48], G = o.gloss || 0;
    for (let y = 1; y < h - 1; y++) for (let x = 1; x < w - 1; x++) {
      const i = y * w + x; if (D[i] >= 0) continue; const X = x + x0, Y = y + y0; if (o.cut && o.cut(X, Y)) continue;
      const nx = H[i - 1] - H[i + 1], ny = H[i - w] - H[i + w], nl = Math.hypot(nx, ny, 2), df = (nx * L[0] + ny * L[1] + 2 * L[2]) / nl; let v = (o.base === undefined ? 0.3 : o.base) + df * (o.k || 0.5) + (o.add ? o.add(X, Y) : 0);
      if (G) { const s = Math.pow(clamp((nx * -0.42 + ny * -0.62 + 2 * 0.66) / nl), 18); v += s * G; } v += BA[((Y & 3) << 2) | (X & 3)] * 0.06; if (D[i] > -1.05 && !o.noEdge) v = Math.min(v * 0.45, 0.3);
      let c = o.C(Math.round(v * 18) / 18); if (o.rim) { const r = clamp((nx * o.rim[0] + ny * o.rim[1]) / nl) * sm(R * 0.75, 0.6, -D[i]); if (r > 0.1) { const q = o.rim[2](0.35 + r * 0.6); c = [c[0] + (q[0] - c[0]) * r, c[1] + (q[1] - c[1]) * r, c[2] + (q[2] - c[2]) * r]; } }
      this.over(X, Y, c, o.a === undefined ? 1 : o.a);
    }
  }
  // 뾰족한 결정·가시·핏줄기: (x,y)에서 ang 쪽으로 L, 반너비 w
  spike(x, y, ang, L, w, C, o = {}) {
    if (L < 2) return; const ca = Math.cos(ang), sa = Math.sin(ang), ex = x + ca * L, ey = y + sa * L, bd = o.bend || 0, li = -ca * 0.6 - sa * 0.0;
    this.each(Math.min(x, ex) - w - Math.abs(bd) - 2, Math.min(y, ey) - w - Math.abs(bd) - 2, Math.max(x, ex) + w + Math.abs(bd) + 2, Math.max(y, ey) + w + Math.abs(bd) + 2, (X, Y) => {
      const dx = X - x, dy = Y - y, u = (dx * ca + dy * sa) / L; if (u < -0.04 || u > 1) return; let v = -dx * sa + dy * ca - bd * u * u; const hw = w * (o.belly ? Math.sin(Math.PI * Math.pow(clamp(u * 0.94 + 0.06), 0.55)) : Math.pow(1 - u, o.pw || 0.8)) + 0.5; if (Math.abs(v) > hw) return;
      const q = v / hw, side = (q * ca * -1 > 0 ? 1 : -1) * (ca >= 0 ? 1 : -1), up = ca >= 0 ? -q : q, e = Math.abs(q) > 1 - 1.2 / hw && hw > 1.4;   // up>0 = 위쪽 면
      let k = o.facet ? (up > 0.12 ? 0.8 : up > -0.18 ? 0.98 : 0.4) - u * 0.08 + (vn(X * 0.35, Y * 0.35, 4) - 0.5) * 0.16 : 0.46 + up * 0.34 + (Math.abs(up - 0.42) < 0.16 ? 0.3 : 0); if (e) k = up > 0 && o.facet ? 0.92 : 0.1; this.over(X, Y, C(clamp(k + (o.add || 0))), o.a === undefined ? 1 : o.a); });
  }
  rock(x, y, r, seed, rot, C = S.rock, glow) {   // 면이 진 돌
    const G = new Rng(seed), n = 6 + (seed % 3), V = []; for (let i = 0; i < n; i++) { const a = (i + G.range(-0.3, 0.3)) / n * TAU + rot, d = r * G.range(0.78, 1.12); V.push([Math.cos(a) * d, Math.sin(a) * d * 0.88]); } const cx = -r * 0.15, cy = -r * 0.2;
    this.each(x - r * 1.3, y - r * 1.3, x + r * 1.3, y + r * 1.3, (X, Y) => { const px = X - x, py = Y - y; let md = 1e9, mi = 0; for (let i = 0; i < n; i++) { const a = V[i], b = V[(i + 1) % n], ex = b[0] - a[0], ey = b[1] - a[1], d = (ex * (py - a[1]) - ey * (px - a[0])) / Math.hypot(ex, ey); if (d < 0) return; if (d < md) md = d; const s1 = (a[0] - cx) * (py - cy) - (a[1] - cy) * (px - cx), s2 = (b[0] - cx) * (py - cy) - (b[1] - cy) * (px - cx); if (s1 >= 0 && s2 < 0) mi = i; }
      const a = V[mi], b = V[(mi + 1) % n], mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2, ml = Math.hypot(mx, my) || 1, f = (-mx * 0.5 - my * 0.85) / ml; let v = 0.42 + f * 0.36 + (vn(X * 0.7, Y * 0.7, seed) - 0.5) * 0.2; if (md < 0.9) v = f > 0.35 ? v + 0.18 : 0.06; if (glow && py > r * 0.15) { const g = glow(0.42); const c = C(v), k = sm(r * 0.1, r, py) * 0.75; this.over(X, Y, [c[0] + g[0] * k, c[1] + g[1] * k, c[2] + g[2] * k].map(q => Math.min(1, q))); return; } this.over(X, Y, C(v)); });
  }
  drop(x, y, r, vx, vy, C, gl = 0.9) {   // 끈적한 방울: 꼬리 + 윗빛
    const sp = Math.hypot(vx, vy) || 1, ux = vx / sp, uy = vy / sp, tl = r * clamp(sp, 0, 3); if (r < 0.4) return; if (r < 1.1) { this.spark(x, y, C(0.62), r > 0.8 ? 1 : 0); return; }
    this.each(x - r - tl - 1, y - r - tl - 1, x + r + tl + 1, y + r + tl + 1, (X, Y) => { const dx = X - x, dy = Y - y, a = -(dx * ux + dy * uy), b = Math.abs(-dx * uy + dy * ux), rr = a <= 0 ? r : r * Math.pow(1 - clamp(a / (tl + 0.01)), 0.9), d = a <= 0 ? Math.hypot(a, b) : b; if (d > rr || a > tl) return; const l = Math.hypot(dx + r * 0.35, dy + r * 0.4); this.over(X, Y, C(d > rr - 0.8 && r > 2.4 ? 0.26 : l < r * 0.36 ? gl : 0.52 + clamp((-dy - dx * 0.5) / r) * 0.24)); });
  }
  glow(x, y, r, C, k, ry = 1) { this.each(x - r, y - r * ry, x + r, y + r * ry, (X, Y) => { const d = Math.hypot(X - x, (Y - y) / ry) / r; if (d < 1) { const v = k * (1 - d) * (1 - d); if (v > 0.03) this.lit(X, Y, C(0.35 + v * 0.6), Math.round(v * 8) / 8 * 0.8); } }); }
  flare(x, y, L, k, C) { this.energy(x - L, y - L, x + L, y + L, C, (X, Y) => { const a = Math.abs(X - x), b = Math.abs(Y - y); return k * (Math.max(0, 1 - a / L) ** 2 * Math.max(0, 1 - b / (1.2 + L * 0.05)) + Math.max(0, 1 - b / (L * 0.8)) ** 2 * Math.max(0, 1 - a / (1.2 + L * 0.05)) + Math.max(0, 1 - Math.hypot(a, b) / (L * 0.3)) ** 1.5); }); }
  // 휘두른 자국: 반지름 R 바깥이 칼날, 안쪽으로 결이 찢어지며 스러진다
  slash(cx, cy, R, th, a0, a1, C, o = {}) {
    const sp = a1 - a0, ry = o.ry || 1, ph = o.ph || 0, tl = o.tail || 2.2, sd = o.seed || 0, k0 = o.k || 1, B = R + 4;
    this.energy(cx - B, cy - B * ry, cx + B, cy + B * ry, C, (X, Y) => { const dx = X - cx, dy = (Y - cy) / ry, d = Math.hypot(dx, dy); let g = Math.atan2(dy, dx) - a0; g -= Math.floor(g / TAU) * TAU; if (g > sp) return 0; const s = g / sp, w = th * Math.pow(Math.sin(Math.PI * clamp(0.03 + (o.sk ? Math.pow(s, o.sk) : s) * 0.94)), 0.75) * sm(0, 0.06, s) * sm(1, 0.93, s); if (w < 0.6) return 0; const q = (R + (o.jag ? (vn(g * R * 0.12, 0, sd + 5) - 0.5) * o.jag : 0) - d) / w; if (q < -0.07 || q > tl) return 0;
      const n = fb(g * R * 0.055 + sd, q * 0.9 - ph * 4, sd + 1, 0, o.loop ? 4 : 0), st = vn(g * R * 0.03 + 9, q * 5.5 - ph * 2, sd + 3, 0, o.loop ? 2 : 0), core = Math.exp(-Math.pow((q - 0.13) / 0.12, 2)), bd = Math.exp(-q * 1.7); const tn = Math.max(0, q - 0.22) * (1.5 - n * 1.3 - st * 1.1); return k0 * (q < 0 ? 0.24 : core * (0.8 + 0.35 * vn(g * R * 0.05, 3, sd)) + Math.exp(-q * 1.15) * (0.3 + 0.62 * st) - tn * 0.62 - (o.dis || 0) * (1.35 - n) * 1.25); }, o); }
  ring(cx, cy, r, w, C, o = {}) {   // 찢긴 고리 충격파
    const ry = o.ry || 1, B = r + w * 2.7 + 3, sd = o.seed || 0; this.energy(cx - B, cy - B * ry, cx + B, cy + B * ry, C, (X, Y) => { const dx = X - cx, dy = (Y - cy) / ry, d = Math.hypot(dx, dy), g = Math.atan2(dy, dx), nw = Math.max(5, Math.round(r / 9)), wv = (loopa(g, 5, sd) - 0.5) * w * (o.wob || 0.9), lick = Math.pow(loopa(g, nw * 2, sd + 9), 3) * Math.min(w, r * 0.55) * 2.6, th = w * (0.35 + 1.1 * loopa(g, 7, sd + 4)), q = (r + wv + lick - d) / th; if (q < -0.3 || q > 3) return 0; const n = loopa(g, nw, sd + 2, q * 0.8 - (o.ph || 0) * 4), n3 = loopa(g, nw * 3, sd + 6, q * 0.35); return (o.k || 1) * (Math.exp(-Math.pow((q - 0.12) / 0.26, 2)) * (0.55 + 0.55 * n3) + (q > 0 ? Math.exp(-q * 0.72) * (n * 1.35 + n3 * 0.6 - 0.44) : 0)) - (o.dis || 0) * (1.62 - n - n3 * 0.4) * 1.15; }, o); }
  rays(cx, cy, r0, r1, n, C, o = {}) {   // 터져 나가는 빛살: 가늘고 길이가 제각각, 중간중간 끊긴다
    const ry = o.ry || 1, G = new Rng((o.seed || 0) * 31 + 7), k = o.k === undefined ? 1 : o.k; for (let i = 0; i < n; i++) { const a = (i + G.range(-0.45, 0.45)) / n * TAU, L = (r1 - r0) * Math.pow(G.range(0.3, 1), 1.3), s0 = r0 * G.range(0.85, 1.25), w = G.range(0.7, 1) * (G.chance(0.25) ? 2.8 : 1.2) * (o.w || 1), ca = Math.cos(a), sa = Math.sin(a) * ry, x0 = cx + ca * s0, y0 = cy + sa * s0, x1 = cx + ca * (s0 + L), y1 = cy + sa * (s0 + L), l2 = (x1 - x0) ** 2 + (y1 - y0) ** 2 || 1, sd = G.range(0, 99);
      this.energy(Math.min(x0, x1) - 4, Math.min(y0, y1) - 4, Math.max(x0, x1) + 4, Math.max(y0, y1) + 4, C, (X, Y) => { const u = ((X - x0) * (x1 - x0) + (Y - y0) * (y1 - y0)) / l2; if (u < 0 || u > 1) return 0; const v = Math.hypot(X - x0 - (x1 - x0) * u, Y - y0 - (y1 - y0) * u), hw = w * Math.pow(Math.sin(Math.PI * Math.pow(u * 0.96 + 0.02, 0.6)), 0.8) + 0.3; if (v > hw) return 0; if (u > 0.45 && vn(u * 9 + sd, 0, 5) < 0.36) return 0; return k * (1.15 - v / hw * 0.6 - u * 0.45); }, o); } }
  crack(x, y, ang, L, seed, C, o = {}) {   // 땅이 갈라진 금 (납작하게): 어두운 틈을 먼저 다 긋고, 그 위에 틈에서 새는 빛
    const ry = o.ry || 0.6, st = 5, Q = [], walk = (x, y, ang, L, seed, w0, sub) => { const G = new Rng(seed), n = Math.floor(L / st); let px = x, py = y, a = ang; for (let i = 0; i < n; i++) { a += G.range(-0.5, 0.5); a += (ang - a) * 0.3; const nx = px + Math.cos(a) * st, ny = py + Math.sin(a) * st * ry, w = (1 - i / n) * w0 + 0.3; Q.push([px, py, nx, ny, w, 1 - i / n]); if (!sub && G.chance(0.16) && i < n - 3 && i > 1) walk(nx, ny, a + (G.chance(0.5) ? 0.9 : -0.9), L * (1 - i / n) * 0.4, seed * 7 + i, w * 0.6, 1); px = nx; py = ny; } }; walk(x, y, ang, L, seed, (o.w || 2.6) * 0.6, 0);
    const k = o.k === undefined ? 1 : o.k, fade = clamp(k * 3); for (const q of Q) this.seg(q[0], q[1] - 1, q[2], q[3] - 1, q[4] + 0.8, C(0.42), 0.5 * fade); for (const q of Q) this.seg(q[0], q[1], q[2], q[3], q[4] + 0.7, C(0.03), fade); if (o.hot) for (const q of Q) if (q[5] * k > 0.12) this.seg(q[0], q[1], q[2], q[3], q[4] * 0.55, o.hot(clamp(0.35 + q[5] * k * 0.6)), 1); }
  seg(x0, y0, x1, y1, w, c, a = 1) { const dx = x1 - x0, dy = y1 - y0, l = dx * dx + dy * dy || 1; this.each(Math.min(x0, x1) - w, Math.min(y0, y1) - w, Math.max(x0, x1) + w, Math.max(y0, y1) + w, (X, Y) => { const u = clamp(((X - x0) * dx + (Y - y0) * dy) / l), d = Math.hypot(X - x0 - dx * u, Y - y0 - dy * u); if (d <= w * 0.5 + 0.35) this.over(X, Y, c, a); }); }
  spark(x, y, c, s = 0) { x = Math.round(x); y = Math.round(y); this.over(x, y, c); if (s > 0) { this.over(x + 1, y, c); this.over(x, y + 1, c); this.over(x + 1, y + 1, c); } if (s > 1) for (const [a, b] of [[-1, 0], [2, 1], [0, -1], [1, 2]]) this.over(x + a, y + b, c, 0.8); }
  flush(p, o = {}) {   // 색 5비트 남짓 · 투명도 5단계 · 어두운 외곽
    const { w, h, d: D, x0, y0 } = this, ol = h2(o.out || "#0a0410"), A = (x, y) => x < 0 || y < 0 || x >= w || y >= h ? 0 : D[(y * w + x) * 4 + 3], q = v => Math.min(255, Math.round(clamp(v) * 42) * 6.07 | 0);
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { if (o.cx && (x + x0 < 0 || x + x0 >= o.cx)) continue; const i = (y * w + x) * 4; let a = D[i + 3]; if (a > 0.1) { a = a > 0.86 ? 1 : Math.max(0.15, Math.round(a * 5) / 5); p.blend(x + x0, y + y0, ((255 << 24) | (q(D[i + 2]) << 16) | (q(D[i + 1]) << 8) | q(D[i])) >>> 0, a); } else if (!o.noOut) { const m = Math.max(A(x - 1, y), A(x + 1, y), A(x, y - 1), A(x, y + 1)); if (m > 0.8) p.blend(x + x0, y + y0, ((255 << 24) | (q(ol[2]) << 16) | (q(ol[1]) << 8) | q(ol[0])) >>> 0, 0.7); } }
  }
}
export const loopa = (g, n, s, y = 0) => fb((g / TAU + 1) % 1 * n, y, s, n, 0);   // 각도 한 바퀴가 이어지는 잡음
