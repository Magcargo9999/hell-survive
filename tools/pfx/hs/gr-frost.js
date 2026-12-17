// 영원의 온실주 냉기 장판 (반복): 유리 씨앗이 깨진 자리에 서리가 엉긴 웅덩이 — 얼음 결정 가지가 뻗고, 반짝이가 돈다. 원점 = 가운데 (가로:세로 = 1.15:1)
import { TAU, cycle } from "../../core/index.js";
import { GLASS, OUT } from "./_gardpal.js";
const D = 1.0, RX = 48, RY = 42;
export const meta = { name: "HS grn frost", desc: "냉기 장판", tags: ["hs"], size: [104, 92], origin: [52, 46], duration: D, loop: true, fps: 10, bg: "ground", options: {} };
const hsh = (x, y) => { const v = Math.sin(x * 12.9898 + y * 78.233) * 43758.5453; return v - Math.floor(v); };
export function draw(p, t) {
  const ph = t / D;
  for (let y = -RY - 2; y <= RY + 2; y++) for (let x = -RX - 2; x <= RX + 2; x++) {
    const a = Math.atan2(y / RY, x / RX), e = Math.sqrt((x / RX) ** 2 + (y / RY) ** 2) / (1 + 0.07 * Math.sin(a * 7 + 1.3)); if (e > 1.04) continue;
    if (e > 0.97) { p.px(x, y, OUT); continue; }
    const k = hsh(Math.round(x / 3), Math.round(y / 3));
    p.px(x, y, e > 0.84 ? GLASS[4] : e > 0.6 ? (k > 0.7 ? GLASS[4] : GLASS[3]) : k > 0.82 ? GLASS[4] : GLASS[2]);
  }
  for (let b = 0; b < 6; b++) {   // 얼음 결정 가지
    const a = b * TAU / 6 + 0.3; let x = 0, y = 0;
    for (let i = 0; i < 34; i++) { x += Math.cos(a); y += Math.sin(a) * RY / RX; p.px(x, y, i < 6 ? GLASS[6] : GLASS[5]); if (i % 8 === 4) for (const s of [-1, 1]) for (let j = 1; j < 6; j++) p.px(x + Math.cos(a + s * 0.8) * j, y + Math.sin(a + s * 0.8) * j * RY / RX, GLASS[5]); }
  }
  cycle(t, D, 7, 5, 0.45, (age, life, r) => { const q = age / life, x = r.range(-38, 38), y = r.range(-32, 32), s = q < 0.5 ? q * 2 : 2 - q * 2; p.px(x, y, GLASS[6]); if (s > 0.5) { p.px(x - 1, y, GLASS[5]); p.px(x + 1, y, GLASS[5]); p.px(x, y - 1, GLASS[5]); p.px(x, y + 1, GLASS[5]); } });
}
