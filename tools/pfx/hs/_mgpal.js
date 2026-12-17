// hell survive v11.05 만균의 어머니 — 컨셉 팔레트(라벤더 균사 · 신경 청록 · 산호 버섯 · 짙은 보라 외곽)
import { hex } from "../../core/index.js";
export const L = ["#1a1226", "#2a1e3d", "#4a3a66", "#7d6a9a", "#a894c4", "#c5b2da", "#eae5f2", "#ffffff"].map(hex);   // 균사 라벤더 (어두움 → 밝음)
export const C = ["#06222c", "#0b3a4a", "#127a8f", "#1fb8cf", "#42e8ff", "#a8f6ff", "#e8fdff", "#ffffff"].map(hex);   // 신경 청록
export const R = ["#2a0a12", "#5a1622", "#a8322e", "#e0453a", "#ff5e45", "#ff9a7a", "#ffd8c8", "#ffffff"].map(hex);   // 산호 버섯
export const OUT = hex("#2a1e3d");
// 도트와 같은 결: 굵은 덩이 + 짙은 보라 외곽선
export function puff(p, x, y, r, K, a = 1) {   // 포자·흙 덩이: K = [어두움, 중간, 밝음, 하이라이트]
  if (r < 0.6 || a <= 0) return;
  p.circle(x, y, r + 1, OUT, a); p.circle(x, y, r, K[0], a); p.circle(x - r * 0.25, y - r * 0.25, r * 0.72, K[1], a); p.circle(x - r * 0.4, y - r * 0.45, r * 0.38, K[2], a);
  if (r >= 2) p.dot(x - r * 0.45, y - r * 0.55, K[3], a);
}
export function root(p, pts, w0, a = 1, K) {   // 굵기가 줄어드는 균사 뿌리 (점 목록, 밑동 → 끝)
  K = K || [L[3], L[5], L[7]];
  if (pts.length < 2) return;
  const Q = []; for (let i = 1; i < pts.length; i++) { const [x0, y0] = pts[i - 1], [x1, y1] = pts[i], m = Math.max(1, Math.ceil(Math.hypot(x1 - x0, y1 - y0) / 0.8)); for (let j = 0; j < m; j++) Q.push([x0 + (x1 - x0) * j / m, y0 + (y1 - y0) * j / m]); }
  Q.push(pts[pts.length - 1]); pts = Q; const n = pts.length;   // 점 사이를 촘촘히 메워 구슬 줄처럼 보이지 않게
  for (let pass = 0; pass < 2; pass++) for (let i = 0; i < n; i++) { const u = i / (n - 1), w = Math.max(0.6, w0 * (1 - u * 0.85)), [x, y] = pts[i];
    if (pass === 0) p.circle(x, y, w + 1, OUT, a); else { p.circle(x, y, w, K[0], a); p.circle(x - w * 0.35, y, Math.max(0.5, w * 0.55), K[1], a); if (w > 1.2) p.dot(x - w * 0.6, y, K[2], a); } }
}
export const SP = [L[3], L[4], L[6], L[7]], SPR = [R[2], R[4], R[5], R[6]], SPC = [C[2], C[3], C[5], C[7]];
export function cloud(p, x, y, r, K, a = 1) {   // 뭉게 덩이 (원 셋이 겹친 모양 — 구슬처럼 보이지 않게)
  if (r < 0.8 || a <= 0) return;
  const B = [[0, 0, 1], [-0.65, 0.25, 0.7], [0.6, 0.3, 0.62], [0.1, -0.45, 0.6]];
  for (const [dx, dy, s] of B) p.circle(x + dx * r, y + dy * r, r * s + 1, OUT, a);
  for (const [dx, dy, s] of B) p.circle(x + dx * r, y + dy * r, r * s, K[0], a);
  for (const [dx, dy, s] of B) p.circle(x + dx * r - r * 0.15, y + dy * r - r * 0.2, r * s * 0.7, K[1], a);
  p.circle(x + r * 0.05, y - r * 0.55, r * 0.3, K[2], a);
}
