// 최면 하트 (반복): 맥박치는 작은 분홍 도트 하트. 원점 = 가운데
import { PINK, heart } from "./_gardpal.js";
const D = 0.5;
export const meta = { name: "HS grn heart", desc: "최면 하트", tags: ["hs"], size: [14, 14], origin: [7, 7], duration: D, loop: true, fps: 8, bg: "ground", options: {} };
export function draw(p, t) { const big = Math.floor(t / D * 4) % 4 === 1; heart(p, 0, 0, big ? 2 : 1, big ? [PINK[4], PINK[5], PINK[7]] : [PINK[3], PINK[4], PINK[6]]); }
