// hell survive v11.07 팔레트 — 영원의 온실주(분홍 꽃잎 · 유리 씨앗 · 금빛 테 · 가시 덩굴) / 티탄(심연 보라)
import { hex } from "../../core/index.js";
export const PINK = ["#2a0a22", "#5a1648", "#8e2a74", "#c4489e", "#ec78c4", "#ffa8dc", "#ffd8ee", "#fff4fa"].map(hex);   // 꽃잎
export const GLASS = ["#0a1e2a", "#164660", "#2a7a98", "#4ab4c8", "#86e2ea", "#c8fafa", "#ffffff"].map(hex);   // 유리 씨앗 · 냉기
export const GOLD = ["#3a2408", "#7a5418", "#c08e34", "#ecc464", "#fff0a8"].map(hex);
export const VINE = ["#1a0c08", "#3e1e12", "#6a3420", "#8e5030", "#b47248"].map(hex);   // 가시 덩굴
export const VOID = ["#0c0418", "#22083e", "#3e1070", "#6420a8", "#8e44d8", "#b884f4", "#e0c8ff", "#ffffff"].map(hex);   // 심연 보라
export const OUT = hex("#12060e");
export function heart(p, x, y, s, K, a = 1) {   // 도트 하트 (s = 1 작은 5×5 · 2 큰 9×8)
  const M = s >= 2 ? ["0110110", "1111111", "1111111", "1111111", "0111110", "0011100", "0001000"] : ["01010", "11111", "11111", "01110", "00100"];
  const w = M[0].length, h = M.length;
  for (let j = -1; j <= h; j++) for (let i = -1; i <= w; i++) {
    const on = (jj, ii) => jj >= 0 && jj < h && ii >= 0 && ii < w && M[jj][ii] === "1";
    if (on(j, i)) p.dot(x + i - (w >> 1), y + j - (h >> 1), j === 0 && i < w / 2 ? K[2] : j >= h - 2 ? K[0] : K[1], a);
    else if (on(j - 1, i) || on(j + 1, i) || on(j, i - 1) || on(j, i + 1)) p.dot(x + i - (w >> 1), y + j - (h >> 1), OUT, a);
  }
}
