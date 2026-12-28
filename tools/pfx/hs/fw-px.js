// hell survive v11.25 포식자의 파도 — 굵은 도트(_px.js): 휘날리는 물띠 · 말려 넘어가는 파도 · 흩날리는 물보라
import { Px, C, TAU, clamp, Rng, vn } from "./_px.js";
export const meta = { name: "HS fish wave px", desc: "포식자의 파도 굵은 도트", tags: ["hs"], size: [300, 220], origin: [180, 130], duration: 1, loop: false, fps: 20, bg: "ground", options: { m: "surge", d: 0.4 } };
const out = (u, k = 2.4) => 1 - Math.pow(1 - clamp(u), k), fr = v => v - Math.floor(v), hs = n => fr(Math.sin(n * 12.9898 + 4.1) * 43758.5453);
// 겹겹이 그려도 두꺼워지지 않는 1칸 외곽선
const edge = (q, Cc) => { const s = q.c.slice(), { w, h } = q, D = [C.water[0] >>> 0, C.violet[0] >>> 0], ok = v => v !== 0 && !D.includes(v); for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const i = y * w + x; if (s[i] !== 0) continue; if ((x && ok(s[i - 1])) || (x < w - 1 && ok(s[i + 1])) || (y && ok(s[i - w])) || (y < h - 1 && ok(s[i + w]))) q.c[i] = Cc[0]; } };
// 휘날리는 물띠: x0(머리 쪽)에서 뒤로 L만큼. 뒤로 갈수록 크게 펄럭이고 비틀려 안팎이 뒤집힌다 (ph 0~1 반복)
const ribbon = (q, o, ph) => {
  const { x0, y0, y1, L, w, A, k, s, Cc } = o, n = o.n || 1, back = o.back || Cc;
  for (let i = 0; i <= L; i++) {
    const v = i / L, x = x0 - i, th = v * k * TAU - ph * TAU * n + s, yc = y0 + (y1 - y0) * Math.pow(v, 0.8) + Math.sin(th) * A * (0.15 + v), tw = Math.sin(th * 0.5 * 2 + 1.1 + s * 0.3), W = w * Math.sin(Math.PI * Math.pow(clamp(v * 0.99 + 0.01), 0.55)) * (0.24 + 0.76 * Math.pow(Math.abs(tw), 0.7)) + 0.6, P = tw < 0 ? back : Cc, d = tw < 0 ? -1 : 0;
    const cut = v > 0.72 ? (v - 0.72) / 0.28 : 0;   // 끝은 결대로 찢어진다
    for (let y = Math.round(yc - W); y <= Math.round(yc + W); y++) {
      const e = (y - yc) / W, row = Math.round(e * 5 + 20) + s * 7, r = hs(Math.floor(row)); if (cut > 0 && r < cut * 1.05) continue;
      const st = fr(i / (26 + r * 30) - ph * n + r * 3) < 0.34; let l = e < -0.62 ? 6 : e < -0.2 ? 5 : e < 0.3 ? 4 : e < 0.7 ? 3 : 2; if (st) l += e < 0.3 ? 1 : 2; q.set(x, y, P, clamp(l + d, 1, 7));
    }
  }
};
// 물방울: 날아가는 쪽으로 길쭉한 도트
const drop = (q, x, y, a, r, Cc, l = 6) => { if (r < 0.5) return; const n = Math.round(r * 2.2); for (let i = 0; i < n; i++) { const w = r * (1 - i / n), X = x - Math.cos(a) * i, Y = y - Math.sin(a) * i; q.each(X - w, Y - w, X + w, Y + w, (px, py, j) => { if (Math.hypot(px - X, py - Y) <= w) q.c[j] = Cc[i < n * 0.35 ? l : l - 2]; }); } };
const foam = (q, x, y, r, sd) => { for (let i = 0; i < 4; i++) { const a = i / 4 * TAU + sd, R = r * (0.6 + 0.4 * hs(sd + i)); q.puff(x + Math.cos(a) * r * 0.6, y + Math.sin(a) * r * 0.45, R, [C.water[0], C.water[2], C.water[3], C.water[5], C.water[6], C.water[7], C.water[7], C.water[7]], 1); } };
// 말려 넘어가는 파도 하나 (f = 넘어가는 쪽): u 0 솟음 → 0.5 말림 → 1 부서져 물보라
const curl = (q, G, x, y, S, f, u, Cc, sd) => {
  const up = out(u / 0.4), roll = clamp((u - 0.1) / 0.55), er = clamp((u - 0.52) / 0.48); if (er >= 1) return;
  const H = S * up, tip = -2.75 + roll * 2.5, N = 46;   // 등줄기: 바닥에서 뒤로 휘어 올랐다가 앞으로 말린다
  const pts = []; for (let i = 0; i <= N; i++) { const v = i / N, a = Math.PI + 0.35 + v * (tip + Math.PI + 0.1) * 0.98, r = H * (1 - v * 0.42); pts.push([x + f * (Math.cos(a) * r * 0.82 + H * 0.1 + er * S * 0.35 * v), y + Math.sin(a) * r * 0.95 - H * 0.12 * (1 - v) + er * S * 0.3 * v, v, a]); }
  for (const [px, py, v] of pts) { const w = S * 0.23 * Math.pow(1 - v, 0.7) * up * (1 - er * 0.85) + 1.2; q.each(px - w, py - w, px + w, py + w, (X, Y, j) => { const d = Math.hypot(X - px, Y - py) / w; if (d > 1) return; const st = vn(Math.atan2(Y - y, X - x) * 5 + sd, Math.hypot(X - x, Y - y) * 0.16 - u * 7, sd + 3); if (er > 0 && st < er * 0.95) return; const k = (1 - d) * 0.42 + st * 0.42 + v * 0.16; if (k + 0.05 > q.H[j]) q.H[j] = 0.14 + k; }); }
  q.commit(Cc);
  // 등줄기 흰 거품 줄 + 갈퀴처럼 뻗는 거품 손가락
  if (er < 0.8) for (let i = 8; i <= N; i += 1) { const [px, py, v, a] = pts[i], w = S * 0.23 * Math.pow(1 - v, 0.7) * up * (1 - er * 0.7) + 1; if (hs(i * 3 + sd) > er) { q.set(px + f * Math.cos(a) * w * 0.86, py + Math.sin(a) * w * 0.86, Cc, 7); q.set(px + f * Math.cos(a) * (w * 0.86 - 1), py + Math.sin(a) * (w * 0.86 - 1), Cc, 6); } }
  if (u > 0.15 && er < 0.75) for (let i = 0; i < 5; i++) { const [px, py, , a] = pts[N - i * 6], b = a + 1.25 + hs(i + sd) * 0.7, l = S * (0.2 + 0.1 * hs(i * 2 + sd)) * (1 - er) * up; foam(q, px + f * Math.cos(a) * 1.5, py + Math.sin(a) * 1.5, S * 0.05 * (1 - er * 0.7) + 0.7, sd + i); for (let k = 0; k < l; k++) { const c = b + k / l * 0.8; const X = px + f * Math.cos(c) * k, Y = py + Math.sin(c) * k; q.set(X, Y, Cc, 7); if (k < l * 0.6) q.set(X, Y + 1, Cc, 6); } }
  for (let i = 0; i < 14; i++) { const t0 = 0.25 + hs(i * 5 + sd) * 0.3; if (u < t0) continue; const t = (u - t0) / (1 - t0), v0 = 0.6 + hs(i * 7 + sd) * 0.9, a = -1.2 + hs(i * 11 + sd) * 1.3, X = x + f * (S * 0.2 + Math.cos(a) * S * 1.25 * t * v0), Y = y - S * 0.85 + Math.sin(a) * S * 0.7 * t * v0 + t * t * S * 1.05; if (Y < y + 4) drop(q, X, Y, f > 0 ? Math.atan2(t * 2 + Math.sin(a), 1) : Math.PI - Math.atan2(t * 2 + Math.sin(a), 1), (1 + hs(i + sd * 3) * 1.8) * (1 - t * 0.6), Cc, 6); }
};
const base = (q, u, R, ry, n, sd) => { const e = clamp((u - 0.45) / 0.55), r = R * (0.45 + 0.55 * out(u)); for (let i = 0; i < n; i++) { const a = i / n * TAU + sd, h = hs(i * 3 + sd); if (h < e) continue; foam(q, Math.cos(a) * r, Math.sin(a) * r * ry, (1.5 + h * 1.7) * (1 - e * 0.5), i + sd); } };
// 공중으로 뿌려지는 물줄기: 포물선을 따라 머리는 굵고 꼬리는 가늘다
const stream = (q, a, v, u, w, g, len, Cc, sd) => { len *= 1 - clamp((u - 0.5) / 0.5) * 0.8; const N = 34, T = k => u - len * k; for (let i = N; i >= 0; i--) { const k = i / N, t = T(k); if (t < 0) continue; const f = 1 - Math.pow(1 - t, 1.7), x = Math.cos(a) * v * f + Math.sin(t * 9 + sd) * 2.5, y = Math.sin(a) * v * f * 1.05 + g * t * t, W = w * Math.pow(Math.sin(Math.PI * Math.pow(k * 0.94 + 0.05, 0.62)), 0.9) * (0.75 + 0.35 * Math.sin(k * 11 - u * 12 + sd)) * (1 - clamp((u - 0.6) / 0.4) * 0.75) + 0.5; if (y > 10) continue; q.each(x - W, y - W, x + W, y + W, (X, Y, j) => { const d = Math.hypot(X - x, Y - y) / W; if (d <= 1) q.c[j] = Cc[Y - y < -W * 0.35 ? 7 : Y - y < W * 0.1 ? (k < 0.4 ? 6 : 5) : Y - y < W * 0.55 ? 4 : 3]; }); } };
export function draw(p, t, o) {
  const u = clamp(t / o.d), m = o.m, q = new Px(-178, -128, 118, 88), G = new Rng(17), W = C.water, V = C.violet;
  if (m === "surge") {   // 몸 뒤: 크게 펄럭이는 물띠 다섯 갈래
    ribbon(q, { x0: 4, y0: -6, y1: -44, L: 150, w: 7, A: 15, k: 1.5, s: 0.4, Cc: V }, u); ribbon(q, { x0: 2, y0: 8, y1: 40, L: 138, w: 7, A: 15, k: 1.4, s: 2.6, Cc: V }, u); edge(q, W);
    ribbon(q, { x0: 14, y0: -10, y1: -20, L: 164, w: 12, A: 17, k: 1.6, s: 1.5, Cc: W }, u); edge(q, W); ribbon(q, { x0: 12, y0: 10, y1: 22, L: 156, w: 12, A: 16, k: 1.5, s: 4.1, Cc: W }, u); edge(q, W);
    ribbon(q, { x0: 16, y0: 0, y1: 0, L: 170, w: 13, A: 13, k: 1.7, s: 5.4, Cc: W }, u); edge(q, W);
    for (let i = 0; i < 26; i++) { const k = fr(u + hs(i)), s = i % 2 ? 1 : -1, r = hs(i * 3); drop(q, 10 - k * (90 + r * 80), s * (10 + r * 14 + k * (16 + hs(i * 5) * 34)), s * 0.3 + Math.PI, (1.1 + hs(i * 7) * 1.9) * (1 - k * 0.7), i % 5 ? W : V, 6); }
  } else if (m === "bow") {   // 몸 앞: 머리가 물을 가르며 위아래로 젖혀지는 물마루 + 앞을 스치는 얇은 띠
    for (const s of [-1, 1]) for (let i = 0; i < 6; i++) { const ph = fr(u + i / 6), a = Math.PI - s * (0.35 + ph * 0.55), x = 40 - ph * 46, y = s * (3 + Math.pow(ph, 0.7) * 24); q.tongue(x, y, a, 20 + 26 * Math.sin(ph * Math.PI), 5.6 * (1 - ph * 0.55), { seed: i, curl: -s * 1.1, wob: 0.35, k: 1.1 - ph * 0.35 }); }
    q.commit(W); for (const s of [-1, 1]) for (let i = 0; i < 4; i++) foam(q, 41 - i * 4.5, s * Math.pow(i / 8, 0.6) * 25, 1.5 + 1.3 * vn(i, Math.round(u * 8) * 1.7, 3), i + s);
    edge(q, W); ribbon(q, { x0: -2, y0: 24, y1: 38, L: 84, w: 4.6, A: 10, k: 1, s: 0.9, Cc: W }, u); ribbon(q, { x0: 4, y0: -25, y1: -40, L: 76, w: 4.2, A: 9, k: 1, s: 3.4, Cc: V }, u); edge(q, W);
    for (let i = 0; i < 12; i++) { const k = fr(u + hs(i + 40)), s = i % 2 ? 1 : -1; drop(q, 46 - k * 60, s * (6 + k * (30 + hs(i) * 20)), Math.PI - s * 0.7, (1 + hs(i * 3) * 1.6) * (1 - k * 0.6), W, 7); }
  } else if (m === "crest") {   // 지나간 자리에 남아 말려 넘어가는 파도
    for (let i = 0; i < 6; i++) stream(q, [-0.5, -0.85, -1.2, -1.55, -2.0, -2.5][i], [84, 74, 66, 58, 50, 46][i], clamp(u * 1.05 - 0.02 - i * 0.02), 2.6, 58, 0.42, i === 1 || i === 4 ? V : W, i + 2); edge(q, W);
    curl(q, G, 4, 2, 37, 1, u, W, 2); edge(q, W); for (let i = 0; i < 11; i++) { const h = hs(i + 5), k = out(u, 1.6); if (h > u * 1.05 - 0.35) drop(q, (i - 5) * (3 + k * 5), 3 + (hs(i * 3) - 0.5) * 7, i < 5 ? Math.PI : 0, (1.4 + h * 1.8) * (1 - u * 0.6), W, 7); }
  } else if (m === "burst" || m === "crash") {   // 출발·끝: 물기둥 + 양쪽으로 넘어가는 파도 + 날리는 물띠
    const z = m === "crash" ? 1.5 : 1, h = Math.sin(Math.PI * Math.pow(clamp(u + 0.03), 0.6)), e = clamp((u - 0.55) / 0.45);
    const S1 = (odd, col, w) => { for (let i = 0; i < 17; i++) if (i % 2 === odd) stream(q, -1.571 + (i - 8) * 0.178 + (hs(i + 3) - 0.5) * 0.12, (70 + hs(i * 5) * 34) * z, clamp(u * 1.06 - hs(i * 7) * 0.08), w * z, 78 * z, 0.46, i % 4 === 1 ? V : W, i); edge(q, W); };
    S1(1, V, 3.7); if (u < 0.62) { const c = Math.sin(Math.PI * clamp(u / 0.62 * 0.9 + 0.1)); for (let i = 0; i < 5; i++) { const s = (i - 2) / 2; q.tongue(s * 7 * z, 4, -1.571 + s * 0.34, (50 - Math.abs(s) * 14) * c * z, 7 * z * c, { seed: i + Math.floor(u * 12) * 3, curl: s, wob: 0.6, k: 1.05 }); } for (let i = 0; i < q.H.length; i++) if (q.H[i] > 0.1) { const X = i % q.w, Y = Math.floor(i / q.w); q.H[i] = 0.3 + q.H[i] * (0.3 + 0.55 * vn(X * 0.42, Y * 0.07 + u * 14, 6)); } q.commit(W); edge(q, W); }
    const cx = (26 + out(u, 1.5) * 26) * z; curl(q, G, cx, 5, 30 * z, 1, u, W, 4); curl(q, G, -cx, 5, 30 * z, -1, u, W, 5); edge(q, W); S1(0, W, 3.2); base(q, u, 50 * z, 0.24, 34, 1);
    for (let i = 0; i < 34; i++) { const a = -0.25 - hs(i + 60) * 2.64, v = 0.5 + hs(i * 3 + 60) * 0.7, k = out(u, 1.7), X = Math.cos(a) * 70 * z * k * v, Y = Math.sin(a) * 82 * z * k * v + u * u * 62 * z; if (Y < 12 && u > 0.06) drop(q, X, Y, Math.atan2(Math.sin(a) + u * 1.9, Math.cos(a)), (1.2 + hs(i * 7) * 2.2) * (1 - u * 0.6), i % 4 ? W : V, 7); }
  } else if (m === "shred") {   // 찢겨 휘날리는 물자락 (뒤로 날리며 돌다 방울로 흩어진다)
    const k = out(u, 1.7); for (const [i, y, s] of [[0, -13, 0.6], [1, 3, 2.4], [2, 16, 4.4]]) ribbon(q, { x0: 26 - k * (42 + i * 8), y0: y * (1 + k * 0.7) + u * u * 16, y1: y * (1 + k * 1.1) + u * u * 16 + (i - 1) * 5, L: Math.round((58 - i * 7) * (1 - u * 0.62)), w: 5.4 * (1 - u * 0.55), A: 8, k: 1.05, s, Cc: i === 1 ? V : W }, u * 1.3); edge(q, W);
    for (let i = 0; i < 9; i++) { const k = out(u, 1.6), s = hs(i + 9) - 0.5; drop(q, -k * (20 + hs(i) * 60), s * 70 * k + u * u * 20, Math.PI + s, (1 + hs(i * 3) * 1.6) * (1 - u * 0.7), W, 7); }
  } else if (m === "bite") {   // 물의 아가리: 이빨이 맞물리고 물이 튄다
    const g = u < 0.4 ? 15 * (1 - Math.pow(u / 0.4, 0.7)) : 0, b = clamp((u - 0.38) / 0.62), z = 1 - b * 0.35;
    if (b > 0) { for (let i = 0; i < 12; i++) { const a = i / 12 * TAU + 0.2; stream(q, a, 34 + hs(i) * 14, b, 2.2, 14, 0.5, i % 3 ? W : V, i); } edge(q, W); }
    if (b < 0.5) { for (const s of [-1, 1]) { for (let i = -3; i <= 3; i++) q.shard(i * 5, s * (g + 9 - i * i * 0.45), s < 0 ? 1.571 : -1.571, (Math.abs(i) === 2 ? 13 : 9) * z, 2.7, C.bone, { b: 0.12 }); q.each(-20, -44, 20, 44, (x, y, i) => { const Y = s * y - g - 9 + x * x * 0.02, T = 7 * Math.sqrt(Math.max(0, 1 - (x / 20) ** 2)) * z; if (Y > 0 && Y < T) q.c[i] = W[Y < 1.6 ? 7 : Y < T * 0.55 ? 5 : 3]; }); } edge(q, W); }
  }
  q.flush(p);
}
