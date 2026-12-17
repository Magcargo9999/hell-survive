// 신경 맥동 구슬 (반복): 실을 타고 흐르는 청록 신경 불꽃 — 가운데 흰 심지, 둘레로 튀는 잔번개, 라벤더 균사 껍질. options.red = 역류(산호)
import { TAU, WHITE, Rng, cycle, sparkle } from "../../core/index.js";
import { L, C, R } from "./_mgpal.js";
const D = 0.4;
export const meta = { name: "HS mgn pulse", desc: "만균 신경 맥동", tags: ["hs"], size: [40, 40], origin: [20, 20], duration: D, loop: true, fps: 20, bg: "ground", options: { red: false } };
export function draw(p, t, o) {
  const K = o.red ? R : C, ph = (t / D) * TAU;
  p.glow(0, 0, 15, K[4], 0.5);
  for (let i = 0; i < 10; i++) {   // 균사 껍질: 흔들리는 라벤더 고리
    const a = (i / 10) * TAU + ph * 0.25, r = 7.5 + Math.sin(ph * 2 + i * 1.7);
    p.px(Math.cos(a) * r, Math.sin(a) * r, i % 3 ? L[4] : L[6]);
  }
  p.circle(0, 0, 5.5, K[2]); p.circle(0, 0, 4.4, K[3]); p.circle(-0.5, -0.5, 3, K[4]); p.circle(-0.8, -0.8, 1.8, K[6]); p.px(-1, -1, WHITE);
  const G = new Rng(Math.floor((t / D) * 8) * 7 + 1);   // 잔번개: 프레임마다 다른 모양
  for (let b = 0; b < 4; b++) {
    let a = G.range(0, TAU), x = Math.cos(a) * 4, y = Math.sin(a) * 4;
    for (let s = 0; s < 3; s++) { a += G.range(-0.7, 0.7); const nx = x + Math.cos(a) * G.range(3, 5), ny = y + Math.sin(a) * G.range(3, 5); p.line(x, y, nx, ny, s ? K[4] : K[5]); x = nx; y = ny; }
    p.px(x, y, K[6]);
  }
  cycle(t, D, 8, 3, 0.3, (age, life, r) => { const q = age / life, a = r.range(0, TAU), d = 6 + q * 10; p.dot(Math.cos(a) * d, Math.sin(a) * d, r.chance(0.4) ? K[6] : K[4], 1 - q); });
  sparkle(p, 0, 0, 2 + Math.sin(ph * 2), K[5], K[6], 0.35);
}
