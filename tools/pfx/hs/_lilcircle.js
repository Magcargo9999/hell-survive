// hell survive v10.86 — 릴세르카 바닥 마법진 (결정화 영역 · 무도회 바닥 · 스포트라이트). rune-circle을 바탕으로 크기·원근·대칭을 고를 수 있게 만든 것.
// 한 바퀴(D초)에 대칭 한 칸(TAU/sym)만큼 돌아 끊김 없이 이어진다.
import { fit, cycle, smooth, ease, sparkle, TAU, WHITE } from "../../core/index.js";
import { floorRing, glyph, mote } from "../arcane/_lib.js";

export function make(o) {
  const { R, SY, D, sym, NR, NS, pat, inner = 0.55, star = 2, flake = true, crystals = 0, column = 0, motesN = 40, rings = [] } = o;
  const RR = R * 0.85, RI = R * inner;
  const at = (g, r) => [Math.cos(g) * r, Math.sin(g) * r * SY];
  const gap = (a, b) => Math.abs(Math.atan2(Math.sin(a - b), Math.cos(a - b)));
  const sideOk = (y, far) => (y < 0) === far;
  function seg(p, a, b, far, c) {   // 바닥에 그린 선: 앞(far=false)·뒤(far=true) 반쪽만
    let [ax, ay] = a, [bx, by] = b;
    if ((ay < 0) !== (by < 0)) { const u = ay / (ay - by), mx = ax + (bx - ax) * u; if ((ay < 0) === far) (bx = mx), (by = 0); else (ax = mx), (ay = 0); }
    else if ((ay < 0) !== far) return;
    p.line(ax, ay, bx, by, c);
  }
  function circle(p, C, t, far) {
    const ph = t / D, spin = (ph * TAU) / sym, keep = far ? (g) => Math.sin(g) < 0 : (g) => Math.sin(g) >= 0;
    const chase = ph * TAU * 2, lit = (g, w) => gap(g, chase) < w || gap(g, chase + Math.PI) < w;
    const tone = (g, hi, lo) => (Math.sin(g) < 0 ? lo : hi);
    floorRing(p, 0, 0, R, SY, (g) => (lit(g, 0.2) ? WHITE : lit(g, 0.5) ? C[6] : tone(g, C[6], C[5])), 1, keep);
    floorRing(p, 0, 0, R - 3, SY, (g) => tone(g, C[4], C[3]), 1, keep);
    floorRing(p, 0, 0, RI, SY, (g) => tone(g, C[5], C[4]), 1, keep);
    for (const k of rings) floorRing(p, 0, 0, R * k, SY, (g) => tone(g, C[4], C[3]), 1, keep);
    floorRing(p, 0, 0, Math.max(3, R * 0.12), SY, (g) => tone(g, C[6], C[5]), 1, keep);
    for (let j = 0; j < NS; j++) {   // 테두리 징
      const g = spin + ((j + 0.5) * TAU) / NS; if (Math.sin(g) < 0 !== far) continue;
      const [x, y] = at(g, R + 3.5), hot = lit(g, 0.3);
      p.px(x, y, hot ? WHITE : tone(g, j % 2 ? C[5] : C[6], C[4]));
      if (j % 2 === 0) for (const dx of [1, -1]) p.px(x + dx, y, hot ? C[6] : tone(g, C[4], C[3]));
    }
    // 별: star개의 정다각형(sym/star 각)이 반대로 돌며 안쪽 고리에 꼭짓점을 댄다
    const nv = sym / star;
    for (let s = 0; s < star; s++) {
      const pts = [...Array(nv).keys()].map((k) => at(-spin + (k * TAU) / nv + (s * TAU) / sym + Math.PI / 2, RI));
      for (let k = 0; k < nv; k++) seg(p, pts[k], pts[(k + 1) % nv], far, far ? C[4] : C[5]);
    }
    if (flake) {   // 가운데 눈꽃 (sym 갈래, 가지 둘)
      for (let k = 0; k < sym; k++) {
        const g = -spin + (k * TAU) / sym + Math.PI / 2, L = RI * 0.78, e = at(g, L);
        seg(p, [0, 0], e, far, far ? C[4] : C[6]);
        for (const q of [0.45, 0.7]) { const b = at(g, L * q); for (const s of [-1, 1]) seg(p, b, [b[0] + Math.cos(g + s * 0.75) * L * 0.22, b[1] + Math.sin(g + s * 0.75) * L * 0.22 * SY], far, far ? C[3] : C[5]); }
      }
    }
    const gs = [...Array(NR).keys()].map((k) => [k, spin + ((k + 0.5) * TAU) / NR]).filter(([, g]) => Math.sin(g) < 0 === far);
    gs.sort((a, b) => Math.sin(a[1]) - Math.sin(b[1]));
    for (const [k, g] of gs) {
      const [x, y] = at(g, RR), hot = lit(g, 0.2), bob = Math.sin(ph * TAU * 4 + 4 * g) * 0.5;
      glyph(p, pat[k % pat.length], x, y + 1 + bob, hot ? WHITE : far ? C[5] : C[6], 1, hot ? C[5] : far ? C[2] : C[3]);
      p.glow(x, y - 2, hot ? 9 : 5, C[5], hot ? 0.45 : far ? 0.1 : 0.2);
    }
    // 서 있는 얼음 결정 (왕관): 바깥 고리 위에 crystals개
    for (let k = 0; k < crystals; k++) {
      const g = spin + (k * TAU) / crystals; if (Math.sin(g) < 0 !== far) continue;
      const [x, y] = at(g, R), hot = lit(g, 0.35), h = 9 + (k % 2) * 5 + Math.sin(ph * TAU * 2 + k) * 1.2;
      for (let yy = 0; yy <= h; yy++) {
        const w = Math.max(0, Math.round((1 - yy / h) * 2.2));
        for (let xx = -w; xx <= w; xx++) p.px(x + xx, y - yy, yy > h - 2 ? WHITE : xx < 0 ? C[4] : xx > 0 ? C[6] : C[5]);
      }
      p.glow(x, y - h * 0.6, hot ? 12 : 7, C[5], hot ? 0.45 : 0.22);
    }
  }
  function motes(p, C, t, far) {
    cycle(t, D, motesN, 5, (g) => g.range(1.1, 1.9), (age, life, r) => {
      const g0 = r.range(0, TAU), r0 = r.pick([R, R, RR, RI]), q = age / life, g = g0 + q * r.range(0.4, 1.0);
      if (Math.sin(g) < 0 !== far) return;
      const rr = r0 * (1 - 0.3 * q), h = 2 + ease.outQuad(q) * r.range(18, 40), x = Math.cos(g) * rr, y = Math.sin(g) * rr * SY - h;
      const a = Math.min(1, q * 5) * (1 - smooth(0.65, 1, q));
      mote(p, x, y, -Math.sin(g) * rr * 0.6, -30 * (1 - q) - 8, r.chance(0.3) ? WHITE : r.chance(0.6) ? C[6] : C[5], r.range(0.55, 0.9), a, 0.3);
    });
    cycle(t, D, Math.round(motesN / 3), 6, 0.45, (age, life, r) => {
      const g = r.range(0, TAU); if (Math.sin(g) < 0 !== far) return;
      const rr = r.range(6, R), x = Math.cos(g) * rr, y = Math.sin(g) * rr * SY - r.range(4, 26), k = Math.sin((age / life) * Math.PI);
      sparkle(p, x, y, 1 + 2.2 * k, C[6], C[5], 0.35 * k);
    });
  }
  return function draw(p, t, opt) {
    const C = fit(opt.palette, 8), pulse = 0.85 + 0.15 * Math.sin((t / D) * TAU * 4), chase = (t / D) * TAU * 2;
    p.glow(0, 0, R * 1.3, C[4], 0.2 * pulse);
    if (column) for (let h = 0; h < column; h += 6) p.glow(0, -h, R * 0.55, C[5], 0.12 * pulse * (1 - h / (column * 1.2)));
    circle(p, C, t, true); motes(p, C, t, true);
    circle(p, C, t, false); motes(p, C, t, false);
    for (const g of [chase, chase + Math.PI]) { const [x, y] = at(g, R); sparkle(p, x, y, 2.5 + Math.sin(t * 30) * 0.8, C[6], C[5], 0.5); p.glow(x, y, 12, C[5], 0.4); }
  };
}
