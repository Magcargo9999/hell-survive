// 업경 도산의 칼날 (정지 8칸 = 솟는 정도): 바닥이 진홍빛으로 갈라지며 은빛 칼날이 솟고, 다 솟으면 칼끝이 번뜩인다. 원점 = 칼 밑동
import { CRIM, SILV, OUT } from "./_ironpal.js";
const D = 0.4;
export const meta = { name: "HS byu blade", desc: "도산 칼날", tags: ["hs"], size: [30, 52], origin: [15, 44], duration: D, loop: false, fps: 20, bg: "ground", options: {} };
export function draw(p, t) {
  const g = Math.min(1, t / (D * 0.82)), H = Math.round(40 * g);
  for (let y = -3; y <= 3; y++) for (let x = -11; x <= 11; x++) {   // 갈라진 바닥 (진홍빛이 새는 금)
    const e = (x / 11) ** 2 + (y / 3.2) ** 2; if (e > 1) continue;
    p.px(x, y, e > 0.75 ? OUT : Math.abs(x) < 3 + g * 3 && Math.abs(y) < 2 ? CRIM[5 + (g > 0.6 ? 1 : 0)] : CRIM[2]);
  }
  for (const [cx, dx] of [[-6, -3], [6, 3]]) { p.line(cx, 0, cx + dx, 2, CRIM[4]); }
  for (let i = 0; i < H; i++) {   // 칼날 (가운데 능선 · 밝은 왼쪽 면 · 어두운 오른쪽 면 · 끝으로 가늘어짐)
    const u = i / 40, hw = i > H - 6 ? Math.max(0, (H - i) * 0.6) : 3.2 - u * 0.4, y = -i - 1;
    for (let dx = -Math.ceil(hw) - 1; dx <= Math.ceil(hw) + 1; dx++) {
      const ax = Math.abs(dx); if (ax > hw + 1) continue;
      p.px(dx, y, ax > hw ? OUT : dx === 0 ? SILV[6] : dx < 0 ? (ax > hw - 1 ? SILV[3] : SILV[5]) : (ax > hw - 1 ? SILV[1] : SILV[2]));
    }
    if (i < 4) { p.px(-4, y, CRIM[4]); p.px(4, y, CRIM[3]); }   // 밑동 핏빛
  }
  if (g >= 1) { const ty = -H - 1; p.px(0, ty - 1, SILV[6]); p.px(-2, ty, SILV[6]); p.px(2, ty, SILV[6]); p.px(0, ty - 3, CRIM[6]); }   // 칼끝 번뜩임
}
