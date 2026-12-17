// 업경의 눈 (반복): 응시 고리 위를 도는 진홍 눈 — 붉은 홍채가 나를 노려보다가 한 번 깜빡인다. 원점 = 가운데
import { CRIM, SILV, OUT } from "./_ironpal.js";
const D = 1.0;
export const meta = { name: "HS byu eye", desc: "업경의 눈", tags: ["hs"], size: [26, 16], origin: [13, 8], duration: D, loop: true, fps: 12, bg: "ground", options: {} };
export function draw(p, t) {
  const q = t / D, open = q > 0.82 && q < 0.94 ? Math.abs(q - 0.88) / 0.06 : 1, RX = 10, RY = 5 * open + 0.6;
  for (let y = -6; y <= 6; y++) for (let x = -11; x <= 11; x++) {
    const lens = Math.abs(y) <= RY * (1 - (x / RX) ** 2); const rim = Math.abs(y) <= RY * (1 - (x / RX) ** 2) + 1.2 && Math.abs(x) <= RX + 1;
    if (!rim) continue; if (!lens) { p.px(x, y, OUT); continue; }
    const ir = Math.hypot(x, y * 1.2);
    p.px(x, y, ir < 1.3 ? OUT : ir < 2.5 ? CRIM[6] : ir < 3.8 ? CRIM[4] : ir < 4.6 ? CRIM[2] : y < 0 ? SILV[6] : SILV[4]);
  }
  if (open > 0.6) p.px(-1, -2, SILV[6]);
}
