// 철식 강철이 쇄도 자국 (반복): 바닥에 떨어진 쇳물 방울 — 가장자리가 식어 검게 굳고, 가운데는 맥박치듯 달아오르며 불티가 오른다. 원점 = 가운데
import { TAU, cycle } from "../../core/index.js";
import { IRON, MOLT, OUT } from "./_ironpal.js";
const D = 0.8, RX = 12, RY = 8;
export const meta = { name: "HS steel trail", desc: "쇳물 방울 자국", tags: ["hs"], size: [32, 30], origin: [16, 18], duration: D, loop: true, fps: 10, bg: "ground", options: {} };
export function draw(p, t) {
  const ph = t / D, pu = 0.5 + 0.5 * Math.sin(ph * TAU);
  for (let y = -RY - 1; y <= RY + 1; y++) for (let x = -RX - 1; x <= RX + 1; x++) {
    const a = Math.atan2(y, x), e = Math.sqrt((x / RX) ** 2 + (y / RY) ** 2) / (1 + 0.1 * Math.sin(a * 3 + 0.7)); if (e > 1.08) continue;
    p.px(x, y, e > 0.96 ? OUT : e > 0.78 ? (y < 0 ? IRON[4] : IRON[2]) : e > 0.6 ? MOLT[2] : e < 0.3 ? (pu > 0.5 ? MOLT[7] : MOLT[6]) : MOLT[4 + Math.round(pu)]);
  }
  cycle(t, D, 4, 2, 0.5, (age, life, r) => { const q = age / life, x = r.range(-6, 6); p.px(x + Math.sin(q * 7 + x) * 1.5, -2 - q * r.range(8, 16), q < 0.5 ? MOLT[6] : MOLT[4]); });
}
