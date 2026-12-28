// hell survive v11.24 굵은 도트 도구 — 받은 이펙트 도트(용암 폭발·검 도깨비 참격)와 같은 규칙:
// 한 점 = 화면 2px · 재질마다 8색 고정(0 = 외곽선 … 7 = 흰 심) · 반투명 없음 · 네온 띠·매끈한 그러데이션 없음 · 마름모 불똥
import { TAU, clamp, Rng, hex } from "../../core/index.js";
import { vn, fb } from "./_hq.js";
export { TAU, clamp, Rng, vn, fb };
const P = (...a) => a.map(hex);
export const C = {
  fire: P("#1a0404", "#480808", "#8a1008", "#d42408", "#f85a10", "#ffa020", "#ffe060", "#fffbe0"), gold: P("#1e0e06", "#4a2408", "#8a4a0c", "#c87c14", "#f0ac28", "#ffd84c", "#fff29a", "#ffffff"),
  ice: P("#08142e", "#123466", "#1f5ca0", "#3a90d8", "#6cc4f4", "#a8e8ff", "#dcfaff", "#ffffff"), curse: P("#0e0420", "#2a0a4a", "#4e1484", "#7c28bc", "#ac4ce4", "#d888fc", "#f4ccff", "#ffffff"),
  bone: P("#160c14", "#3c2a34", "#6c5450", "#a0866c", "#d0b890", "#ecdcb4", "#fff6dc", "#ffffff"), jade: P("#041416", "#0c3436", "#14605c", "#24948a", "#54c8b4", "#9cecd4", "#dcfff0", "#ffffff"),
  blood: P("#160208", "#3e0410", "#780a18", "#b41424", "#e83034", "#ff6c58", "#ffb89c", "#ffffff"), abyss: P("#12001a", "#3a0450", "#6c0c90", "#a81cd0", "#dc48f4", "#f890ff", "#ffd4ff", "#ffffff"),
  violet: P("#0a0420", "#1e0e4c", "#3a2088", "#5c3cc8", "#8664f0", "#b49cff", "#e2d8ff", "#ffffff"), water: P("#04122c", "#0a2c60", "#1454a0", "#2486dc", "#54b8f8", "#9ce0ff", "#dcf8ff", "#ffffff"),
  rock: P("#0e0a0e", "#2a2026", "#4a3a3e", "#6e5852", "#947a68", "#bc9e80", "#e2c8a0", "#fff0d0"), smoke: P("#120c18", "#241a2c", "#3a2c42", "#54425a", "#705c72", "#8e7a8c", "#b0a0ac", "#d8ccd0"), steel: P("#0c0c18", "#24263a", "#444a62", "#6c7690", "#98a4bc", "#c4d0e0", "#ecf4fc", "#ffffff"),
};
export class Px {
  constructor(x0, y0, x1, y1) { this.x0 = x0; this.y0 = y0; this.w = x1 - x0 + 1; this.h = y1 - y0 + 1; this.c = new Uint32Array(this.w * this.h); this.H = new Float32Array(this.w * this.h); this.pal = [C.fire]; }
  id(x, y) { x = Math.round(x) - this.x0; y = Math.round(y) - this.y0; return x < 0 || y < 0 || x >= this.w || y >= this.h ? -1 : y * this.w + x; }
  each(x0, y0, x1, y1, f) { x0 = Math.max(this.x0, Math.floor(x0)); y0 = Math.max(this.y0, Math.floor(y0)); x1 = Math.min(this.x0 + this.w - 1, Math.ceil(x1)); y1 = Math.min(this.y0 + this.h - 1, Math.ceil(y1)); for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) f(x, y, (y - this.y0) * this.w + x - this.x0); }
  set(x, y, C, l) { const i = this.id(x, y); if (i >= 0) this.c[i] = C[clamp(l | 0, 0, 7)]; }
  heat(i, v) { if (v > this.H[i]) this.H[i] = v; }
  // 불길·물·저주 한 가닥: 뿌리에서 휘어 뻗는 혓바닥. 가운데 밝은 심줄 → 가장자리 진한 색
  tongue(x, y, a, L, w, o = {}) {
    if (L < 2) return; const N = Math.ceil(L), cv = o.curl || 0, sd = o.seed || 0, k = o.k === undefined ? 1 : o.k; let px = x, py = y, an = a; const pts = []; for (let i = 0; i <= N; i++) { const u = i / N; pts.push([px, py, u]); an = a + cv * u * u + (vn(u * 3.2 + sd * 7, sd, 3) - 0.5) * (o.wob === undefined ? 0.5 : o.wob); px += Math.cos(an) * L / N; py += Math.sin(an) * L / N * (o.ry || 1); }
    for (const [cx, cy, u] of pts) { const hw = w * (o.belly ? Math.pow(Math.sin(Math.PI * Math.pow(u * 0.93 + 0.07, 0.6)), 0.8) : Math.pow(1 - u, 0.7)) * (0.82 + 0.36 * vn(u * 6 + sd * 3, 5, 7)) + 0.45; this.each(cx - hw, cy - hw, cx + hw, cy + hw, (X, Y, i) => { const d = Math.hypot(X - cx, Y - cy) / hw; if (d <= 1) this.heat(i, k * (0.2 + 0.8 * Math.pow(1 - d, 0.85)) * (1 - u * 0.5)); }); }
  }
  ball(x, y, r, k = 1) { this.each(x - r, y - r, x + r, y + r, (X, Y, i) => { const d = Math.hypot(X - x, Y - y) / r; if (d <= 1) this.heat(i, k * (0.18 + 0.82 * (1 - d))); }); }
  puff(x, y, r, Cc, s = 0) { this.each(x - r - 1, y - r - 1, x + r + 1, y + r + 1, (X, Y, i) => { const d = Math.hypot(X - x, Y - y); if (d > r) return; const l = Math.hypot(X - x + r * 0.35, Y - y + r * 0.45) / r; this.c[i] = Cc[clamp((l < 0.45 ? 4 : l < 0.85 ? 3 : 2) + s, 1, 6)]; }); }   // 연기 덩이 (3단 명암)
  dia(x, y, r, Cc, top = 7) { x = Math.round(x); y = Math.round(y); const R = Math.round(r); if (R < 1) { this.set(x, y, Cc, top - 1); return; } for (let j = -R; j <= R; j++) for (let i = -R; i <= R; i++) { const d = Math.abs(i) + Math.abs(j); if (d <= R) this.set(x + i, y + j, Cc, d === 0 ? top : d < R * 0.6 ? top - 1 : top - 3); } if (R > 1) for (const [a, b] of [[R + 1, 0], [-R - 1, 0], [0, R + 1], [0, -R - 1]]) this.set(x + a, y + b, Cc, top - 3); }   // 마름모 불똥
  line(x0, y0, x1, y1, w, k = 1) { const L = Math.hypot(x1 - x0, y1 - y0) || 1, ux = (x1 - x0) / L, uy = (y1 - y0) / L; this.each(Math.min(x0, x1) - w - 1, Math.min(y0, y1) - w - 1, Math.max(x0, x1) + w + 1, Math.max(y0, y1) + w + 1, (X, Y, i) => { const u = ((X - x0) * ux + (Y - y0) * uy) / L, v = Math.abs((Y - y0) * ux - (X - x0) * uy); if (u < 0 || u > 1) return; const hw = w * Math.pow(Math.sin(Math.PI * (u * 0.96 + 0.02)), 0.8) + 0.3; if (v <= hw) this.heat(i, k * (1.05 - v / hw * 0.6)); }); }   // 양 끝이 뾰족한 섬광 줄
  // 결이 있는 초승달 칼자국: 바깥 날은 희고, 안쪽은 휘두른 결을 따라 갈라진다
  blade(cx, cy, R, th, a0, a1, o = {}) {
    const sp = a1 - a0; if (sp < 0.06) return; const sd = o.seed || 0, ry = o.ry || 1, er = o.er || 0, k = o.k || 1; this.each(cx - R - 3, cy - (R + 3) * ry, cx + R + 3, cy + (R + 3) * ry, (X, Y, i) => { const dx = X - cx, dy = (Y - cy) / ry, d = Math.hypot(dx, dy); let g = Math.atan2(dy, dx) - a0; g -= Math.floor(g / TAU) * TAU; if (g > sp) return; const s = g / sp, w = th * Math.pow(Math.sin(Math.PI * Math.pow(clamp(s), o.sk || 1)), 0.8); if (w < 0.7) return; const q = (R - d) / w; if (q < 0 || q > 1.5) return;
      const st = vn(q * th * 0.55 + sd * 9, g * R * 0.035 + (o.ph || 0) * 3, sd + 1, 0, 0), fine = vn(q * th * 1.1 + 40, g * R * 0.07 + (o.ph || 0) * 6, sd + 5), lim = 0.72 + st * 0.62 - er * 1.35; if (q > lim) return; if (er > 0 && fine < er * 0.75 && q > 0.12) return;   // 안쪽 끝이 결대로 들쭉날쭉
      let v = q < 0.13 ? 1 : q < 0.26 ? 0.84 : 0.72 - q * 0.42 + (fine - 0.5) * 0.42; if (q > lim - 0.12) v = Math.min(v, 0.2); this.heat(i, k * clamp(v, 0.16, 1)); });
  }
  commit(Cc, o = {}) { const lo = o.lo || 0.1, a = o.lv || [0.17, 0.3, 0.44, 0.58, 0.72, 0.87]; for (let i = 0; i < this.H.length; i++) { const v = this.H[i]; if (v > lo) { let l = 1; for (const t of a) if (v > t) l++; this.c[i] = Cc[l]; } } this.H.fill(0); }   // 세기 → 8색 칸
  mass(Cc, r = 2, l = 0) { const s = this.c.slice(), { w, h } = this; for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { if (s[y * w + x] !== 0) continue; let n = false; for (let j = -r; j <= r && !n; j++) for (let i = -r; i <= r; i++) { if (Math.abs(i) + Math.abs(j) > r) continue; const a = x + i, b = y + j; if (a >= 0 && b >= 0 && a < w && b < h && s[b * w + a] !== 0) { n = true; break; } } if (n) this.c[y * w + x] = Cc[l]; } }   // 둘레 어두운 덩어리(외곽선)
  // 면이 둘인 결정·파편
  shard(x, y, a, L, w, Cc, o = {}) { if (L < 2) return; const ca = Math.cos(a), sa = Math.sin(a), b = o.b === undefined ? 0.35 : o.b; this.each(x - L - 2, y - L - 2, x + L + 2, y + L + 2, (X, Y, i) => { const dx = X - x, dy = Y - y, u = (dx * ca + dy * sa) / L, v = -dx * sa + dy * ca; if (u < 0 || u > 1) return; const hw = w * (u < b ? 0.55 + 0.45 * u / b : (1 - u) / (1 - b)) + 0.35; if (Math.abs(v) > hw) return; const up = ca >= 0 ? -v : v, ed = hw - Math.abs(v) < 1; this.c[i] = Cc[ed && up < 0 ? 1 : ed ? 5 : up > hw * 0.15 ? 6 - (u > 0.7 ? 1 : 0) : up > -hw * 0.25 ? 4 : 2]; }); }
  rock(x, y, r, s, Cc = C.rock) { r = Math.max(1, r); this.each(x - r - 1, y - r - 1, x + r + 1, y + r + 1, (X, Y, i) => { const dx = X - x, dy = Y - y, g = Math.atan2(dy, dx), R = r * (0.8 + 0.35 * vn(g * 1.6 + 9, s, 3)); if (Math.hypot(dx, dy) > R) return; const l = -dx * 0.5 - dy * 0.85; this.c[i] = Cc[l > R * 0.35 ? 5 : l > -R * 0.2 ? 3 : 1]; }); }
  art(rows, x, y, Cc, mir) { rows.forEach((r, j) => { for (let i = 0; i < r.length; i++) { if (r[i] === "." || r[i] === " ") continue; this.set(x - r.length + i, y + j, Cc, +r[i]); if (mir) this.set(x + r.length - 1 - i, y + j, Cc, +r[i]); } }); }
  erase(f) { this.each(this.x0, this.y0, 9999, 9999, (x, y, i) => { if (this.c[i] !== 0 && f(x, y)) this.c[i] = 0; }); }
  flush(p) { const { w, h } = this; for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const c = this.c[y * w + x]; if (c !== 0) p.px(x + this.x0, y + this.y0, c >>> 0); } }
}
// 해골 (왼쪽 절반, 좌우 대칭) — 위턱까지 / 아래턱
export const SKULL = ["..........00000", ".......00044555", ".....0044555666", "....04455566666", "...034555666666", "..0344556666666", "..0344556666666", ".03444556666666", ".03444555666666", ".03344555566666", ".03344455555555", ".03333444444445", ".02300000344444", ".02000000023444", ".02000000002344", ".02000000001344", ".01000000001344", ".01200000012330", "..0120000123300", "..0012222333000", "...001223330003", ".....0122334434", "......012334444", "......012343434", "......006060606", "......005050505", ".......00000000"];
export const JAW = ["......000000000", "......006060606", "......035050505", ".......03434343", "........0344444", ".........033444", "..........00000"];
