// 쌍두천사 튕김 반짝임 (한 번): 네 갈래 금빛 별빛이 뻗었다 사라진다. 원점 = 가운데
import { GOLD } from "./_holypal.js";
const D = 0.3;
export const meta = { name: "HS twa ting", desc: "튕김 반짝임", tags: ["hs"], size: [36, 36], origin: [18, 18], duration: D, loop: false, fps: 20, bg: "ground", options: {} };
export function draw(p, t) {
  const q = t / D, L = 4 + 12 * q, a = 1 - q;
  for (let i = 1; i <= L; i++) { const c = i < L * 0.4 ? GOLD[5] : GOLD[3]; p.dot(i, 0, c, a); p.dot(-i, 0, c, a); p.dot(0, i, c, a); p.dot(0, -i, c, a); }
  p.dot(0, 0, GOLD[5], a); p.dot(1, 1, GOLD[4], a); p.dot(-1, -1, GOLD[4], a); p.dot(1, -1, GOLD[4], a); p.dot(-1, 1, GOLD[4], a);
}
