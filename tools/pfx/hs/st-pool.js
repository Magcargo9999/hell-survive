// 철식 강철이 쇳물 장판 (반복): 식은 무쇠 테두리 안에서 쇳물이 소용돌이치고, 검은 쇠똥이 떠다니며, 기포가 터져 불티가 튄다. 원점 = 가운데 (가로:세로 = 1.5:1)
import { TAU, cycle } from "../../core/index.js";
import { IRON, MOLT, OUT } from "./_ironpal.js";
const D = 1.2, RX = 64, RY = 43;
export const meta = { name: "HS steel pool", desc: "쇳물 장판", tags: ["hs"], size: [140, 100], origin: [70, 50], duration: D, loop: true, fps: 10, bg: "ground", options: {} };
const hsh = (x, y) => { const v = Math.sin(x * 12.9898 + y * 78.233) * 43758.5453; return v - Math.floor(v); };
export function draw(p, t) {
  const ph = t / D;
  for (let y = -RY - 2; y <= RY + 2; y++) for (let x = -RX - 3; x <= RX + 3; x++) {
    const a = Math.atan2(y / RY, x / RX), w = 1 + 0.05 * Math.sin(a * 5 + 1) + 0.03 * Math.sin(a * 9);
    const e = Math.sqrt((x / RX) ** 2 + (y / RY) ** 2) / w; if (e > 1.06) continue;
    if (e > 0.98) { p.px(x, y, OUT); continue; }
    if (e > 0.86) { const k = hsh(Math.round(x / 2), Math.round(y / 2)); p.px(x, y, e < 0.9 ? MOLT[1] : y < 0 && k > 0.4 ? IRON[4] : k > 0.6 ? IRON[3] : IRON[2]); continue; }   // 식은 무쇠 테두리
    const sw = Math.sin(a * 2 - ph * TAU + e * 7) + 0.6 * Math.sin(a * 3 + ph * TAU * 2 - e * 4);   // 소용돌이
    const rx = x / RX, ry = y / RY, sa = ph * TAU, rr = Math.hypot(rx, ry), ra = Math.atan2(ry, rx) - sa * 0.5 + rr * 1.6;   // 떠다니는 쇠똥 덩이 (소용돌이를 따라 돈다)
    const slag = Math.sin(Math.cos(ra) * rr * 9 + 1.1) * Math.sin(Math.sin(ra) * rr * 9 + 2.3) > 0.55 && rr > 0.2;
    p.px(x, y, slag ? (e > 0.6 ? IRON[2] : IRON[3]) : e < 0.25 ? (sw > 0.9 ? MOLT[7] : MOLT[6]) : e < 0.5 ? (sw > 0.6 ? MOLT[6] : MOLT[5]) : e < 0.72 ? (sw > 0.4 ? MOLT[5] : MOLT[4]) : MOLT[3]);
  }
  for (const [bx, by, k] of [[-28, -9, 0], [16, 12, 1], [34, -16, 2], [-6, 20, 3], [4, -4, 4]]) {   // 기포
    const q = (ph * 2 + k * 0.29) % 1;
    if (q < 0.7) { const r = 0.6 + q * 2.4; p.circle(bx, by, r, MOLT[5]); p.dot(bx - r * 0.4, by - r * 0.4, MOLT[7]); }
    else { const u = (q - 0.7) / 0.3; p.ring(bx, by, 1.5 + u * 3, 1, MOLT[6], 1 - u); }
  }
  cycle(t, D, 8, 5, 0.5, (age, life, r) => { const q = age / life, x = r.range(-28, 28), y = r.range(-16, 16); p.px(x + r.range(-4, 4) * q, y - q * r.range(12, 26), q < 0.5 ? MOLT[7] : MOLT[5]); });
}
