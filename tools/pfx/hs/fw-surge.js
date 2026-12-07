// hell survive v10.89 포식자의 파도 — 마해룡을 감싸고 앞으로 찢고 나가는 물살 (반복). 오른쪽(+x)으로 달린다.
// 원점 = 마해룡 머리. 뒤로 길게 꼬리 물살, 앞으로 물의 아가리(위·아래 턱 + 이빨)가 열렸다 닫히고, 공허 번개가 물살을 타고 흐른다.
import { cycle, sparkle, Rng, TAU, WHITE } from "../../core/index.js";
import { DEEP as C, VOID as V } from "./_fwpal.js";
const D = 0.4, BACK = 190, JAW = 64;
export const meta = { name: "HS fish surge", desc: "포식자의 파도 물살", tags: ["hs"], size: [BACK + JAW + 40, 130], origin: [BACK + 10, 65], duration: D, loop: true, fps: 20, bg: "ground", options: {} };
const hw = (x) => x < -40 ? 6 + 30 * Math.pow((x + BACK) / (BACK - 40), 0.8) : 36 - 22 * Math.pow((x + 40) / 50, 1.6);   // 물살 반폭 (꼬리 가늘게 → 몸통 굵게 → 아가리 쪽으로 좁아짐)
export function draw(p, t) {
  const ph = t / D;
  const edge = (x, s) => hw(x) * (1 + 0.16 * Math.sin(x * 0.075 - ph * TAU * 2 + s) + 0.07 * Math.sin(x * 0.21 + ph * TAU * 3 + s * 2));   // 일렁이는 물살 가장자리 (위·아래 따로)
  for (let x = -BACK; x <= 10; x++) {   // 물살 몸통 (줄무늬가 뒤로 흐름)
    const wt = edge(x, 0), wb = edge(x, 2.1), fade = x < -BACK + 40 ? (x + BACK) / 40 : 1;
    for (let y = -Math.round(wt) - 1; y <= Math.round(wb) + 1; y++) {
      const w = y < 0 ? wt : wb, e = Math.abs(y) / w; if (e > 1.05) continue;
      if (e > 0.9) { p.dot(x, y, ((x + Math.round(ph * 24)) % 5) ? C[6] : WHITE, fade); continue; }   // 거품 가장자리
      const hsh = Math.sin(y * 12.9898) * 43758.5453, rnd = hsh - Math.floor(hsh), len = 0.18 + rnd * 0.3;
      const streak = rnd > 0.55 && (((x / (40 + rnd * 50) + ph * 2 + rnd) % 1 + 1) % 1) < len;   // 줄마다 길이·속도가 다른 물결 줄
      const col = streak ? (e < 0.5 ? C[5] : C[6]) : e > 0.72 ? C[5] : e > 0.45 ? C[4] : e > 0.2 ? C[3] : C[2];
      if (fade < 1) p.dot(x, y, col, fade); else p.px(x, y, col);
    }
  }
  for (let k = 0; k < 6; k++) {   // 가장자리에서 뒤로 굴러가는 물마루 (작은 소용돌이)
    const x0 = 8 - ((k * 36 + ph * 72) % (BACK - 20)), sgn = k % 2 ? 1 : -1, w = edge(x0, sgn > 0 ? 2.1 : 0), r = 3 + 3 * (x0 + BACK) / BACK;
    for (let i = 0; i < 14; i++) { const a = (i / 14) * TAU * 0.8 + ph * TAU, rr = r * (1 - i / 20); p.px(x0 + Math.cos(a) * rr, sgn * (w + 1) + Math.sin(a) * rr * 0.8, i < 4 ? WHITE : C[6]); }
  }
  const open = 0.22 + 0.5 * Math.pow(Math.sin(ph * Math.PI), 2);   // 아가리: 열렸다 → 한 번에 닫힘
  for (const s of [-1, 1]) {
    for (let k = 0; k <= JAW; k++) {   // 턱 곡선 (두께 4)
      const u = k / JAW, ang = open * (1 - u * 0.55), r = k;
      const x = 6 + Math.cos(ang) * r, y = s * (Math.sin(ang) * r + 10 * Math.sin(u * Math.PI) * (1 - u) + 8);
      for (let d = -1; d < 6; d++) p.px(x, y + s * d, d < 0 ? C[1] : d === 0 ? WHITE : d < 2 ? C[6] : d < 4 ? C[5] : C[3]);   // 턱 (바깥 어두운 테두리)
      if (k % 8 === 4 && u < 0.92) { const L = 9 - u * 4; for (let i = 0; i < L; i++) for (let j = -2; j <= 2; j++) if (Math.abs(j) <= (L - i) / L * 2.4) p.px(x + j, y - s * (i + 1), i > L - 3 ? WHITE : Math.abs(j) > 1 ? C[5] : C[6]); }   // 이빨 (안쪽으로)
    }
  }
  p.glow(JAW * 0.7, 0, 26, C[5], 0.35 + 0.2 * Math.sin(ph * TAU));
  const R = new Rng(Math.floor(ph * 8) + 3);   // 공허 번개 (프레임마다 다른 모양)
  for (let b = 0; b < 2; b++) { let x = R.range(-150, -40), y = R.range(-20, 20); for (let i = 0; i < 7; i++) { const nx = x + R.range(12, 22), ny = y + R.range(-9, 9); p.line(x, y, nx, ny, i % 2 ? V[3] : V[2]); x = nx; y = Math.max(-hw(x) + 3, Math.min(hw(x) - 3, ny)); } }
  cycle(t, D, 22, 2, 0.35, (age, life, r) => {   // 물보라: 아가리 끝에서 뒤로 튐
    const q = age / life, s = r.chance(0.5) ? 1 : -1, x = JAW * r.range(0.5, 1) - q * r.range(60, 140), y = s * (r.range(18, 40) + q * r.range(10, 30));
    p.dot(x, y, r.chance(0.3) ? WHITE : C[r.chance(0.5) ? 6 : 5], 1 - q);
  });
  sparkle(p, JAW + 4, 0, 3 + 2 * Math.sin(ph * TAU * 2), WHITE, C[6], 0.7);
}
