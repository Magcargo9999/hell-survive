// 삼지창 물줄기 사슬 구슬 (정지 2칸): 0 물빛 · 1 붉게 팽팽해진 물방울. 원점 = 가운데
import { SEA, FOAM, OUT, RED } from "./_seapal.js";
const D = 1.0;
export const meta = { name: "HS kg bead", desc: "물줄기 사슬", tags: ["hs"], size: [16, 12], origin: [8, 6], duration: D, loop: true, fps: 2, bg: "ground", options: {} };
export function draw(p, t) {
  const red = Math.floor(t * 2 + 1e-6) % 2 === 1, K = red ? [RED[1], RED[3], RED[4], RED[5]] : [SEA[3], SEA[5], SEA[6], SEA[7]];
  for (let y = -4; y <= 4; y++) for (let x = -6; x <= 6; x++) { const e = (x / 6) ** 2 + (y / 4) ** 2; if (e > 1) continue; p.px(x, y, e > 0.72 ? OUT : y > 1 ? K[0] : e > 0.4 ? K[1] : K[2]); }
  p.px(-2, -2, FOAM); p.px(-1, -2, K[3]);
}
