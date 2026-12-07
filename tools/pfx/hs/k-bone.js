// hell survive v10.88 뼈 투사체 (스킬 카드): 오른쪽을 보는 작은 뼈 한 조각 (한 장) — 게임이 날아가는 방향으로 돌린다
import { PAL, fit } from "../../core/index.js";
export const meta = { name: "HS bone", desc: "뼈 투사체", tags: ["hs"], size: [20, 12], origin: [10, 6], duration: 0.1, loop: true, fps: 10, bg: "ground", options: { palette: PAL.bone } };
const ROWS = [
  "..xx.......xx..",
  ".xddx.....xddx.",
  ".xdlxxxxxxxdlx.",
  "..xllhhhhhhllx.",
  "..xddddddddddx.",
  ".xdlxxxxxxxdlx.",
  ".xddx.....xddx.",
  "..xx.......xx..",
];
export function draw(p, t, o) {
  const C = fit(o.palette, 7), M = { x: C[1], d: C[4], l: C[5], h: C[6] };
  ROWS.forEach((row, y) => [...row].forEach((ch, x) => { if (M[ch]) p.px(x - 7, y - 4, M[ch]); }));
}
