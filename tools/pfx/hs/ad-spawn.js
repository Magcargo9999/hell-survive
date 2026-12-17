// 해군 제독 어인 수병 소집 (한 번): 바닥에 소용돌이 물웅덩이가 열리며 물보라가 치솟는다. 원점 = 가운데
import { TAU, cycle } from "../../core/index.js";
import { SEA, FOAM, OUT } from "./_seapal.js";
const D = 0.6;
export const meta = { name: "HS adm spawn", desc: "수병 소집 소용돌이", tags: ["hs"], size: [96, 70], origin: [48, 44], duration: D, loop: false, fps: 18, bg: "ground", options: {} };
export function draw(p, t) {
  const q = t / D, R = 18 + 26 * Math.sqrt(q), a = 1 - q * q;
  for (let y = -Math.ceil(R * 0.42) - 1; y <= Math.ceil(R * 0.42) + 1; y++) for (let x = -Math.ceil(R) - 1; x <= Math.ceil(R) + 1; x++) {
    const e = Math.hypot(x / R, y / (R * 0.42)); if (e > 1.06) continue;
    if (e > 0.96) { p.dot(x, y, OUT, a); continue; }
    const sw = Math.sin(Math.atan2(y / 0.42, x) * 3 - e * 8 + q * 20);
    p.dot(x, y, sw > 0.6 ? FOAM : e < 0.3 ? SEA[1] : sw > 0 ? SEA[5] : SEA[3], a);
  }
  cycle(t, D, 14, 5, 0.45, (age, life, r) => { const u = age / life, x = r.range(-R * 0.8, R * 0.8); p.dot(x, -u * r.range(16, 34) + 30 * u * u, u < 0.5 ? FOAM : SEA[6], 1 - u); });
}
