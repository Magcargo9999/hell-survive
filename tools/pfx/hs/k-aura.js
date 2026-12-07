// hell survive v10.88 불길 오라 (스킬 카드): 발밑 타원을 따라 불길이 일렁이는 고리 (반복) — R 100 · 원근 0.7, 게임은 반경/100 배로 그린다
import { PAL, fit, cycle, smooth, ease, TAU, WHITE } from "../../core/index.js";
import { floorRing } from "../arcane/_lib.js";
const R = 100, SY = 0.7, D = 1.2, N = 30;
export const meta = { name: "HS fire aura", desc: "불길 오라", tags: ["hs"], size: [2 * R + 24, Math.round(2 * R * SY) + 50], origin: [R + 12, Math.round(R * SY) + 38], duration: D, loop: true, fps: 10, bg: "ground", options: { palette: PAL.fire } };
function tongue(p, C, x, y, h, w) {   // 불 혀 하나 (아래 넓고 위로 가늘게)
  for (let yy = 0; yy < h; yy++) { const u = yy / h, ww = Math.max(0, Math.round(w * (1 - u) * (1 - u * 0.3))); for (let xx = -ww; xx <= ww; xx++) p.px(x + xx + Math.round(Math.sin(u * 3 + x) * u * 1.5), y - yy, u > 0.8 ? C[6] : Math.abs(xx) === ww ? C[3] : u > 0.45 ? C[5] : C[4]); }
}
function side(p, C, t, far) {
  const ph = (t / D) * TAU, keep = far ? (g) => Math.sin(g) < 0 : (g) => Math.sin(g) >= 0;
  floorRing(p, 0, 0, R, SY, (g) => (Math.sin(g) < 0 ? C[4] : C[5]), 1, keep);
  floorRing(p, 0, 0, R - 2, SY, C[3], 0.8, keep);
  const list = [...Array(N).keys()].map((k) => (k / N) * TAU + ph / N).filter((g) => (Math.sin(g) < 0) === far).sort((a, b) => Math.sin(a) - Math.sin(b));
  for (const g of list) { const k = Math.round(g * 7), h = 6 + 6 * (0.5 + 0.5 * Math.sin(ph * 2 + k)) + (k % 3) * 2; tongue(p, C, Math.cos(g) * R, Math.sin(g) * R * SY, h, 2 + (k % 2) * 0.7); }
  cycle(t, D, 22, 4, 0.7, (age, life, r) => { const g = r.range(0, TAU); if ((Math.sin(g) < 0) !== far) return; const q = age / life; p.dot(Math.cos(g) * R * r.range(0.85, 1.05), Math.sin(g) * R * SY - 4 - ease.outQuad(q) * 26, r.chance(0.4) ? C[6] : C[5], 1 - smooth(0.5, 1, q)); });
}
export function draw(p, t, o) {
  const C = fit(o.palette, 8);
  for (let y = -R * SY; y <= R * SY; y += 3) for (let x = -R; x <= R; x += 3) { const d = Math.hypot(x / R, y / (R * SY)); if (d > 0.72 && d < 0.95) p.dot(x + ((y / 3) & 1) * 1.5, y, C[d > 0.86 ? 4 : 3], 0.35 * (d - 0.7) / 0.25); }   // 고리 안쪽 열기 (가장자리에만 성긴 점)
  side(p, C, t, true); side(p, C, t, false);
}
