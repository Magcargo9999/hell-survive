// 해군 제독 닻 후려치기 궤적 (반복 · 이어 붙이는 타일): 녹슨 물살 띠 — 하얀 물마루 + 청록 물살 + 녹 부스러기. 가로 16px 주기. 원점 = 왼쪽 끝 가운데
import { TAU } from "../../core/index.js";
import { SEA, FOAM, OUT } from "./_seapal.js";
import { hex } from "../../core/index.js";
const RUST = ["#4a2010", "#8a4220", "#c07038"].map(hex);
const D = 0.25, T = 16;
export const meta = { name: "HS adm slash", desc: "닻 후려치기 물살", tags: ["hs"], size: [T, 20], origin: [0, 10], duration: D, loop: true, fps: 16, bg: "ground", options: {} };
export function draw(p, t) {
  const ph = t / D;
  for (let x = 0; x < T; x++) {
    const w = 6 + Math.round(Math.sin(TAU * (x / T - ph)) * 1.3);
    for (let y = -w; y <= w; y++) { const u = (y + w) / (2 * w); p.px(x, y, Math.abs(y) === w ? OUT : u < 0.2 ? FOAM : u < 0.45 ? SEA[6] : u < 0.75 ? SEA[4] : SEA[3]); }
    if ((x * 5 + Math.floor(ph * 16)) % 7 === 0) p.px(x, 3, RUST[2]);
    if ((x * 3 + Math.floor(ph * 16)) % 9 === 0) p.px(x, -w - 1, FOAM);
  }
}
