// hell survive v10.88 회전 칼날 (스킬 카드): 날 8개 톱니 수리검이 돈다 — 한 바퀴(0.5초)에 날 한 칸(TAU/8)만 돌아 이어진다. 게임은 b.rot로 프레임을 고른다
import { hex, TAU, WHITE } from "../../core/index.js";
const R = 13, ST = ["#141019", "#2c2633", "#4e4658", "#7c7488", "#aea8ba", "#dcd8e6", "#ffffff"].map(hex), EDGE = hex("#ff7a3a"), HUB = hex("#c8281e");
export const meta = { name: "HS spin blade", desc: "회전 칼날", tags: ["hs"], size: [40, 40], origin: [20, 20], duration: 0.5, loop: true, fps: 32, bg: "ground", options: {} };
export function draw(p, t) {
  const rot = (t / 0.5) * (TAU / 8);
  for (let y = -R - 1; y <= R + 1; y++) for (let x = -R - 1; x <= R + 1; x++) {
    const r = Math.hypot(x + 0.5, y + 0.5), a = Math.atan2(y + 0.5, x + 0.5) - rot;
    const u = ((a / (TAU / 8)) % 1 + 1) % 1, saw = 0.34 + 0.66 * Math.pow(1 - u, 1.6);   // 톱니: 한쪽은 곧고 한쪽은 비스듬
    const edge = R * saw; if (r > edge + 0.2) continue;
    if (r < 2.2) { p.px(x, y, r < 1.2 ? WHITE : HUB); continue; }
    if (r < 3.6) { p.px(x, y, ST[1]); continue; }
    const lit = Math.cos(a + rot - (-2.3)), rim = edge - r < 1.1;   // 빛은 왼쪽 위에서
    const k = Math.max(0, Math.min(6, Math.round(3 + lit * 2 + (rim ? 1.5 : 0) - r / R)));
    p.px(x, y, rim && u > 0.82 ? EDGE : ST[k]);
  }
  p.ring(0, 0, 3.6, 0.6, ST[5], 0.8);
}
