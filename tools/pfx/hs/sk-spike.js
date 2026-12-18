// 스켈레톤 마왕 뼈 가시 다발 (한 번): 갈라진 바닥에서 분홍 영혼불을 머금은 뼈 가시 셋이 솟았다가 바스러진다. 원점 = 밑동 가운데
import { cycle } from "../../core/index.js";
import { BONE, SOUL, OUT } from "./_holypal.js";
const D = 0.8;
export const meta = { name: "HS skel bone spike", desc: "뼈 가시", tags: ["hs"], size: [60, 76], origin: [30, 66], duration: D, loop: false, fps: 18, bg: "ground", options: {} };
export function draw(p, t) {
  const q = t / D, rise = Math.min(1, q / 0.18), a = q < 0.6 ? 1 : 1 - (q - 0.6) / 0.4;
  for (let x = -20; x <= 20; x++) for (let y = -4; y <= 4; y++) { const e = (x / 20) ** 2 + (y / 4) ** 2; if (e <= 1) p.dot(x, y, e > 0.8 ? OUT : Math.abs(x) < 6 && Math.abs(y) < 2 ? SOUL[4] : BONE[0], a); }
  for (const [ox, hh, lean] of [[-11, 40, -3], [0, 60, 0], [11, 44, 3]]) {
    const H2 = Math.round(hh * rise);
    for (let i = 0; i < H2; i++) {
      const u = i / hh, w = 6 * (1 - u) + 0.6, cx = ox + lean * u;
      for (let dx = -Math.ceil(w) - 1; dx <= Math.ceil(w) + 1; dx++) {
        const e = Math.abs(dx) / w; if (e > 1.2) continue;
        p.dot(Math.round(cx + dx), -i, e > 1 ? OUT : dx > w * 0.35 ? SOUL[4] : dx > 0 ? SOUL[3] : e > 0.6 ? BONE[2] : i % 9 === 4 ? BONE[2] : BONE[3], a);
      }
    }
    if (H2 > 4) p.dot(Math.round(ox + lean), -H2, BONE[4], a);
  }
  if (q > 0.6) cycle(t, D, 10, 4, 0.3, (age, life, r) => { const u = age / life; p.dot(r.range(-16, 16), -r.range(4, 50) + u * 22, BONE[3], 1 - u); });
}
