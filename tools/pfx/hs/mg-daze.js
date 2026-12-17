// 휘청 (반복, 머리 위): 청록 신경 불티 셋과 라벤더 포자 별이 비스듬한 타원을 그리며 돈다
import { TAU, WHITE, sparkle } from "../../core/index.js";
import { L, C } from "./_mgpal.js";
const D = 0.9;
export const meta = { name: "HS mgn daze", desc: "만균 휘청", tags: ["hs"], size: [76, 34], origin: [38, 17], duration: D, loop: true, fps: 16, bg: "ground", options: {} };
export function draw(p, t) {
  const ph = (t / D) * TAU;
  for (let k = 0; k < 5; k++) {
    const a = ph + (k / 5) * TAU, x = Math.cos(a) * 28, y = Math.sin(a) * 8, front = Math.sin(a) > 0;
    for (let j = 1; j < 6; j++) { const b = a - j * 0.12; p.dot(Math.cos(b) * 28, Math.sin(b) * 8, k % 2 ? L[4] : C[3], (1 - j / 6) * (front ? 0.9 : 0.5)); }   // 꼬리
    if (k % 2) { p.px(x, y, L[6]); p.px(x - 1, y, L[5]); p.px(x + 1, y, L[5]); p.px(x, y - 1, L[5]); p.px(x, y + 1, L[5]); }
    else sparkle(p, x, y, front ? 3 : 2, C[4], C[6], 0.4);
  }
}
