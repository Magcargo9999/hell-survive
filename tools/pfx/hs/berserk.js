// 광란 (hell survive): blood rage erupts — the floor splits, crimson flame tongues burst up round the body
import { Particles, Lights, P, PF, Rng, fit, band, flare, sparkle, clamp, smooth, ease, TAU, WHITE, hex, mix } from "../../core/index.js";

export const meta = {
  name: "Berserk",
  desc: "Red streaks clench in, a crimson flash, the floor splits in glowing cracks, a ring of blood-red flame tongues bursts up round the body and rises into embers and steam.",
  tags: ["rage", "buff", "fire", "aura", "one-shot"],
  size: [240, 200], origin: [120, 150], duration: 1.6, loop: false, fps: 30, bg: "ground",
  options: { palette: ["#14040a", "#3a0a14", "#6a101c", "#a01824", "#d42a30", "#ff5a50", "#ff9a8a", "#ffe0d0"], reach: 64, sy: 0.55, seed: 7 },
};

const T0 = 0.16, CY = -24, STEAM = hex("#5a3a40");

export function create(o) {
  const C = fit(o.palette, 8), R = new Rng(o.seed), RE = o.reach, SY = o.sy, floor = () => 0;
  const ps = new Particles({ rng: R, ground: floor, sparks: [C[7], C[6], C[5], C[4]] }), lights = new Lights();
  const cracks = Array.from({ length: 9 }, (_, i) => {   // jagged floor cracks radiating out
    const a = (i / 9) * TAU + R.range(-0.25, 0.25), pts = [[0, 0]]; let x = 0, y = 0, L = RE * R.range(0.55, 0.9), n = 5;
    for (let k = 1; k <= n; k++) { const d = L * k / n, b = a + R.range(-0.35, 0.35); x = Math.cos(b) * d; y = Math.sin(b) * d * SY; pts.push([x, y]); }
    return { pts, d: R.range(0, 0.06) };
  });
  const tongues = Array.from({ length: 14 }, (_, i) => {   // blood-red flame tongues round the body
    const a = (i / 14) * TAU + R.range(-0.2, 0.2), r = R.range(14, 26);
    return { x: Math.cos(a) * r, y: Math.sin(a) * r * SY, h: R.range(26, 52), w: R.range(3, 5), d: R.range(0, 0.1), l: R.range(0.45, 0.75), ph: R.range(0, TAU) };
  });
  let t = 0, burst = false;
  return {
    update(dt) {
      t += dt;
      if (t < T0 && R.chance(80 * dt)) {
        const a = R.range(0, TAU), d = R.range(22, 40), T = R.range(0.08, 0.12), v = (d * 3) / (Math.exp(3 * T) - 1);
        ps.spawn(P.STREAK, Math.cos(a) * d, CY + Math.sin(a) * d * 0.8, -Math.cos(a) * v, -Math.sin(a) * v * 0.8, T, R.chance(0.5) ? C[6] : C[5]);
      }
      if (t >= T0 && !burst) {
        burst = true;
        lights.add(0, CY, 90, C[4], 0.8, 0.5); lights.add(0, CY, 24, WHITE, 0.6, 0.07);
        for (let i = 0; i < 46; i++) { const a = R.range(0, TAU), sp = R.range(150, 320); ps.spawn(P.SPARK, Math.cos(a) * 6, CY, Math.cos(a) * sp, Math.sin(a) * sp * 0.6 - 90, R.range(0.25, 0.6)); }
      }
      if (t > T0 && t < T0 + 0.6 && R.chance(30 * dt)) {   // the rage keeps boiling off: embers and steam
        const a = R.range(0, TAU), r = R.range(6, 22);
        ps.spawn(P.EMBER, Math.cos(a) * r, -R.range(4, 30), R.range(-20, 20), -R.range(40, 90), R.range(0.5, 1), R.chance(0.5) ? C[6] : C[5]);
        if (R.chance(0.4)) ps.spawn(P.VAPOUR, Math.cos(a) * r, -R.range(10, 30), R.range(-10, 10), -R.range(20, 40), R.range(0.4, 0.7), STEAM, R.range(3, 6));
      }
      ps.update(dt); lights.update(dt);
    },
    drawBack(p) {
      const a = t - T0;
      if (a > 0) {
        const k = 1 - smooth(0.6, 1.3, a);
        for (const c of cracks) {   // glowing cracks open fast then cool
          const g = clamp((a - c.d) / 0.12), n = Math.max(1, Math.round(g * (c.pts.length - 1)));
          const pts = c.pts.slice(0, n + 1);
          p.polyline(pts, a < 0.15 ? C[7] : a < 0.4 ? C[5] : C[3], k);
          for (const [x, y] of pts) p.glow(x, y, 6, C[4], 0.25 * k);
        }
        const u = a / 0.4;
        if (u < 1) band(p, 0, 0, 8 + RE * ease.outQuart(u), SY, Math.max(2, 10 * (1 - u)), 1.2 - u, [C[2], C[3], C[5], C[7]], (g) => Math.sin(g) < 0, u < 0.15);
      }
      ps.draw(p, "back");
    },
    draw(p) {
      const a = t - T0;
      if (a >= 0 && a < 0.24) {
        const q = a / 0.24;
        flare(p, 0, CY, 46 * Math.pow(1 - q, 1.3), 1 - q, C);
        if (q < 0.3) p.circle(0, CY, 11 * (1 - q * 3) + 2, WHITE);
        p.glow(0, CY, 54, C[5], 0.45 * (1 - q));
      }
      if (a > 0) {
        const u = a / 0.4;
        if (u < 1) band(p, 0, 0, 8 + RE * ease.outQuart(u), SY, Math.max(2, 10 * (1 - u)), 1.2 - u, [C[2], C[3], C[5], C[7]], (g) => Math.sin(g) >= 0, u < 0.15);
        const k = 1 - smooth(0.3, 1.1, a);
        p.glow(0, -4, 40, C[3], 0.35 * k);   // a pool of red light on the floor
      }
      for (const g of tongues) {
        const q = (a - g.d) / g.l; if (q <= 0 || q >= 1) continue;
        const H = g.h * Math.sin(Math.PI * Math.pow(q, 0.6)), n = 8, pts = [];
        for (let k = 0; k <= n; k++) { const u = k / n; pts.push([g.x + Math.sin(t * 16 + g.ph + u * 3.2) * 3 * u, g.y - H * u, g.w * (1 - u) * (1 - 0.35 * q) + 0.4]); }
        for (let k = 0; k < n; k++) { const [x0, y0, w0] = pts[k], [x1, y1] = pts[k + 1]; p.beam(x0, y0, x1, y1, w0 * 2 + 1, k < 2 ? C[4] : C[3]); }   // outer flame
        for (let k = 0; k < n - 2; k++) { const [x0, y0, w0] = pts[k], [x1, y1] = pts[k + 1]; p.beam(x0, y0, x1, y1, Math.max(1, w0 * 0.9), q < 0.3 ? C[7] : k < 2 ? C[6] : C[5]); }   // hot core
        p.glow(g.x, g.y - H * 0.4, 14, C[5], 0.3 * (1 - q));
      }
      ps.draw(p, "front"); lights.draw(p);
    },
  };
}
