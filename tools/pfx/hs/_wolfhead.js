// 옆모습 늑대 머리 (오른쪽을 봄, 원점 = 무는 자리). 턱은 경첩을 축으로 벌어진다
const H = [-27, 5];
const UP = [[27, -3], [28, -8], [25, -12], [20, -12], [9, -14], [3, -20], [-5, -25], [-8, -30], [-8, -40], [-11, -49], [-18, -39], [-21, -30], [-24, -31], [-28, -43], [-33, -49], [-35, -36], [-36, -27], [-50, -31], [-45, -20], [-62, -17], [-49, -8], [-66, 0], [-48, 3], [-53, 11], [-36, 8], [-27, 5], [-14, 2], [-2, -1], [12, -1], [23, -1]];
const LO = [[-27, 4], [-12, 5], [4, 3], [16, 2], [20, 5], [17, 10], [4, 13], [-10, 17], [-22, 19], [-33, 27], [-35, 18], [-50, 21], [-42, 10]];
export const UT = [[20, 11, 3], [13, 5, 2.2], [7, 5, 2.2], [1, 6, 2.4], [-5, 5, 2.2], [-11, 4, 2]];   // 윗니: x, 길이, 반폭
export const LT = [[16, 9, 2.6], [10, 4, 2], [4, 5, 2.2], [-2, 4, 2], [-8, 4, 2]];
const inP = (P, x, y) => { let c = false; for (let i = 0, j = P.length - 1; i < P.length; j = i++) { const [a, b] = P[i], [d, e] = P[j]; if ((b > y) !== (e > y) && x < (d - a) * (y - b) / (e - b) + a) c = !c; } return c; };
const tooth = (T, x, y, dir) => { for (const [tx, L, w] of T) { const base = dir > 0 ? -2 - Math.max(0, -tx) * 0.16 + 0 : 4 + Math.max(0, -tx) * 0.05, v = (y - (dir > 0 ? (tx > 0 ? -1.5 : -1.5 - tx * 0.22) : (tx > 0 ? 3 : 3.5))) * dir; if (v < 0 || v > L) continue; if (Math.abs(x - tx + v * 0.1) <= w * (1 - v / L) + 0.25) return 1 - v / L + 0.01; } return 0; };
// (x, y) → [부위, 머리 좌표 x, y] · 0 없음 1 위턱 2 아래턱 3 윗니 4 아랫니 5 입속
export function headAt(X, Y, op, s = 1) {
  const x = X / s, y = Y / s, rot = a => { const c = Math.cos(a), n = Math.sin(a), dx = x - H[0], dy = y - H[1]; return [H[0] + dx * c - dy * n, H[1] + dx * n + dy * c]; };
  const [ux, uy] = rot(op * 0.62), [lx, ly] = rot(-op * 0.5);
  if (tooth(UT, ux, uy, 1)) return [3, ux, uy]; if (op > 0.1 && tooth(LT, lx, ly, -1)) return [4, lx, ly];
  if (inP(UP, ux, uy)) return [1, ux, uy]; if (inP(LO, lx, ly)) return [2, lx, ly];
  if (op > 0.12 && x > H[0] - 1 && x < -4) { const a = Math.atan2(y - H[1], x - H[0]); if (a > -op * 0.62 - 0.12 && a < op * 0.5 + 0.12 && Math.hypot(x - H[0], y - H[1]) < 22) return [5, x, y]; }
  return [0, x, y];
}
// 시간 → 자세: 뒤에서 달려들며 벌리고(0~.26) → 다물고(.26~.34) → 물고 흔들다 → 흩어진다
export function pose(u) { const k = Math.min(1, u / 0.3); return { x: -34 * Math.pow(1 - k, 1.7) + (u > 0.36 && u < 0.6 ? (Math.floor(u * 20) % 2 ? 2 : -2) : 0), op: u < 0.22 ? 0.75 + 0.35 * (u / 0.22) : u < 0.31 ? 0.45 : 0, s: 1, hit: Math.max(0, (u - 0.3) / 0.7), gone: Math.max(0, (u - 0.58) / 0.42) }; }
