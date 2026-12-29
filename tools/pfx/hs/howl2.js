// 지옥의 울부짖음 (hell survive): a roar that blows out in jagged sound waves along the floor
import { Particles, Lights, P, PF, Rng, fit, band, flare, sparkle, clamp, smooth, ease, TAU, WHITE, hex, mix } from "../../core/index.js";

export const meta = {
  name: "Hell howl 2x",
  desc: "Breath rushes in to the jaws, a white roar flash, three jagged sound waves race out over the floor one after another, wind streaks and dust thrown outward, sparks twinkle out.",
  tags: ["roar", "shockwave", "nova", "aoe", "one-shot"],
  size: [480, 300], origin: [240, 165], duration: 1.4, loop: false, fps: 30, bg: "ground",
  options: { palette: ["#041a24", "#073448", "#0b5a78", "#1890b4", "#35d6e8", "#8af0ff", "#d4fbff", "#ffffff"], reach: 208, sy: 0.55, seed: 4 },
};

const T0 = 0.14, CY = -34, WAVES = [0, 0.11, 0.22], DUST = hex("#4a5a6a");

export function create(o) {
  const C = fit(o.palette, 8), R = new Rng(o.seed), REACH = o.reach, SY = o.sy, floor = () => 0;
  const ps = new Particles({ rng: R, ground: floor, sparks: [C[7], C[6], C[5], C[4]] }), lights = new Lights();
  const front = (t, d) => { const u = (t - T0 - d) / 0.55; return u <= 0 ? -1 : (10 + (REACH - 10) * ease.outQuart(clamp(u))) * (1 - 0.12 * WAVES.indexOf(d)); };
  // jag profile per wave: a sound wave is not a clean ring
  const jag = WAVES.map(() => Array.from({ length: 24 }, () => R.range(-1, 1)));
  let t = 0, roared = false;
  return {
    update(dt) {
      t += dt;
      if (t < T0 && R.chance(90 * dt)) {   // the breath: streaks rush in to the jaws
        const a = R.range(0, TAU), d = R.range(26, 48), T = R.range(0.08, 0.12), v = (d * 3) / (Math.exp(3 * T) - 1);
        ps.spawn(P.STREAK, Math.cos(a) * d, CY + Math.sin(a) * d * 0.7, -Math.cos(a) * v, -Math.sin(a) * v * 0.7, T, R.chance(0.5) ? C[6] : C[5]);
      }
      if (t >= T0 && !roared) {
        roared = true;
        lights.add(0, CY, 120, C[4], 0.7, 0.5); lights.add(0, CY, 30, WHITE, 0.6, 0.08);
        for (let i = 0; i < 70; i++) {   // wind streaks thrown out flat along the floor
          const a = R.range(0, TAU), sp = R.range(286, 546);
          ps.spawn(P.MOTE, Math.cos(a) * 8, R.range(-6, -1) + Math.sin(a) * 4 * SY, Math.cos(a) * sp, Math.sin(a) * sp * SY, R.range(0.25, 0.55), R.chance(0.4) ? C[6] : C[4]);
        }
        for (let i = 0; i < 30; i++) { const a = R.range(0, TAU), sp = R.range(180, 390); ps.spawn(P.SPARK, Math.cos(a) * 4, CY, Math.cos(a) * sp, Math.sin(a) * sp * 0.6 - 60, R.range(0.2, 0.5)); }
      }
      const fr = front(t, 0);
      if (fr > 0 && t < T0 + 0.5 && R.chance(80 * dt)) {   // dust kicked up at the leading edge
        const a = R.range(0, TAU);
        ps.spawn(P.DUST, Math.cos(a) * fr, Math.sin(a) * fr * SY, Math.cos(a) * 30, Math.sin(a) * 30 * SY - 8, R.range(0.5, 0.9), mix(DUST, C[3], 0.35), R.range(3, 6));
      }
      ps.update(dt); lights.update(dt);
    },
    drawBack(p) {
      for (const [i, d] of WAVES.entries()) {
        const r = front(t, d), u = (t - T0 - d) / 0.55;
        if (r > 0 && u < 1) band(p, 0, 0, r, SY, Math.max(2, (14 - i * 3) * (1 - u)), 1.2 - u, [C[2], C[3], C[5], C[7]], (g) => Math.sin(g) < 0, u < 0.12);
      }
      ps.draw(p, "back");
    },
    draw(p) {
      const a = t - T0;
      if (a >= 0 && a < 0.22) {   // the roar: a flare at the jaws and a pressure ring in the air
        const q = a / 0.22;
        flare(p, 0, CY, 64 * Math.pow(1 - q, 1.3), 1 - q, C);
        if (q < 0.3) p.circle(0, CY, 12 * (1 - q * 3) + 2, WHITE);
        p.glow(0, CY, 60, C[5], 0.4 * (1 - q));
        const ra = 13 + 90 * ease.outCubic(q);
        p.ring(0, CY, ra, Math.max(1, 3 * (1 - q)), q < 0.3 ? C[7] : C[5], 0.9 - 0.8 * q);
      }
      for (const [i, d] of WAVES.entries()) {
        const r = front(t, d), u = (t - T0 - d) / 0.55;
        if (!(r > 0 && u < 1)) continue;
        band(p, 0, 0, r, SY, Math.max(2, (14 - i * 3) * (1 - u)), 1.2 - u, [C[2], C[3], C[5], C[7]], (g) => Math.sin(g) >= 0, u < 0.12);
        // jagged crests riding the wave
        const J = jag[i];
        for (let k = 0; k < 24; k++) {
          const g = (k / 24) * TAU + u * 0.4, rr = r + J[k] * 8, x = Math.cos(g) * rr, y = Math.sin(g) * rr * SY;
          const tip = 5 + 7 * (1 - u) * (0.6 + 0.4 * J[k]);
          p.line(x, y, x + Math.cos(g) * tip, y + Math.sin(g) * tip * SY - 1, u < 0.3 ? C[7] : C[5], 1 - u);
        }
        p.glow(0, 0, r, C[4], 0.12 * (1 - u));
      }
      if (a > 0.25 && a < 0.9) for (let k = 0; k < 6; k++) {   // glints left hanging in the air
        const g = k * 1.05 + 0.3, rr = 52 + k * 23, s = 1 - smooth(0.25, 0.9, a);
        sparkle(p, Math.cos(g) * rr, CY + Math.sin(g) * rr * 0.4, 3 * s + 1, C[6], C[4], 0.5 * s);
      }
      ps.draw(p, "front"); lights.draw(p);
    },
  };
}
