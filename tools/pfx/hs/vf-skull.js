// 파리지옥이 뱉은 해골 (반복): 피 묻은 작은 해골이 빙글빙글 돌며 날아간다. 원점 = 가운데
import { TAU } from "../../core/index.js";
import { BLOOD, OUT } from "./_lavapal.js";
import { hex } from "../../core/index.js";
const BONE = ["#4a3a30", "#9a8a74", "#d8ccb4", "#f4ecdc"].map(hex);
const D = 0.4;
export const meta = { name: "HS vf skull", desc: "날아가는 해골", tags: ["hs"], size: [26, 26], origin: [13, 13], duration: D, loop: true, fps: 16, bg: "ground", options: {} };
export function draw(p, t) {
  const a = (t / D) * TAU, c = Math.cos(a), s = Math.sin(a);
  const M = ["0011111100", "0111111110", "1111111111", "1100110011", "1100110011", "1111111111", "0111001110", "0011111100", "0010101000"];
  for (let j = -1; j <= M.length; j++) for (let i = -1; i <= 10; i++) {
    const on = (jj, ii) => jj >= 0 && jj < M.length && ii >= 0 && ii < 10 && M[jj][ii] === "1";
    const X = i - 4.5, Y = j - 4, x = X * c - Y * s, y = X * s + Y * c;
    if (on(j, i)) p.px(x, y, (j === 3 || j === 4) && (i === 2 || i === 3 || i === 6 || i === 7) ? OUT : j < 2 ? BONE[3] : j > 6 ? BONE[1] : BONE[2]);
    else if (on(j - 1, i) || on(j + 1, i) || on(j, i - 1) || on(j, i + 1)) p.px(x, y, OUT);
  }
  p.dot(3 * c, 3 * s, BLOOD[4]); p.dot(-2 * s + c, 2 * c + s, BLOOD[3]);
}
