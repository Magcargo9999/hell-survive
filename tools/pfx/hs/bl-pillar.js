// The beam's slam, strands, rings and the sparks thrown along the floor are adapted from Sprite Fusion's
// open-source holy-light (https://www.spritefusion.com/pixel-art-vfx/holy-light), MIT License, Copyright (c) 2026 Hugo Duprez.
import { Particles, Lights, P, Rng, fit, band, sparkle, clamp, smooth, ease, rand, TAU, WHITE, mix, READY } from "../../core/index.js";

export const meta = {
  name: "Blood pillar",
  desc: "성혈랑 피의 비 기둥 (respawn-beam에서 사람을 뺀 것, 2배용 크기)",
  tags: ["spawn", "respawn", "beam", "teleport", "scanline", "light", "one-shot"],
  size: [190, 200],
  origin: [95, 182],
  duration: 2.5,
  loop: false,
  fps: 30,
  bg: "ground",
  options: {
    palette: ["#061e1b", "#0c3e36", "#136a5a", "#1f9c80", "#45d1a8", "#a8f5d8", "#ffffff"],
    width: 19.5,
    seed: 12,
  },
};

const SLAM = 0.32, WRITE0 = SLAM + 0.08, WRITE = 0.95, DONE = WRITE0 + WRITE, LIFT = DONE + 0.12;
export function create(o) {
  const C = fit(o.palette, 7), R = new Rng(o.seed), floor = () => 0, BW = o.width;
  
  const ps = new Particles({ rng: R, ground: floor, sparks: [WHITE, C[5], C[4], C[3]] }), lights = new Lights();
  const TOPY = -177;
  // strands of brighter light running down the beam, each at its own offset and shimmer
  const strands = Array.from({ length: 6 }, (_, i) => ({ o: rand(i, 1) * 1.6 - 0.8, f: 1 + rand(i, 2) * 3, w: rand(i, 3) }));
  let t = 0, slammed = false, finished = false;
  const DROP = 0.07;
  const width = (t) => (t < SLAM - DROP ? 0 : t < SLAM ? BW * 0.6 : t < LIFT ? BW * (1 + 0.4 * Math.exp(-(t - SLAM) * 10)) * (0.92 + 0.08 * Math.sin(t * 40)) : BW * (1 - ease.outCubic(clamp((t - LIFT) / 0.3))));
  // the beam lifts away bottom first once the character is written
  const bottom = (t) => (t < LIFT ? 0 : -195 * ease.inCubic(clamp((t - LIFT) / 0.4)));

  return {
    update(dt) {
      t += dt;
      // the guide: motes drawn in to the spot along the floor
      if (t < SLAM && R.chance(0.5)) {
        const s = R.sign(), D = R.range(18, 40), T = R.range(0.15, 0.25), v = (D * 3) / (Math.exp(3 * T) - 1);
        ps.spawn(P.STREAK, s * D, -R.range(0, 3), -s * v, 0, T, R.chance(0.5) ? C[5] : C[4]);
      }
      if (!slammed && t >= SLAM) {
        slammed = true;
        lights.add(0, -28, 64, C[4], 1, 0.5);
        lights.add(0, -52, 80, C[5], 1.1, 0.4);
        lights.add(0, -9, 24, WHITE, 0.9, 0.12);
        for (let i = 0; i < 40; i++) {
          const s = R.sign(), sp = R.range(60, 135);
          ps.spawn(P.SPARK, s * R.range(0, 6), -1, s * sp, -R.range(20, 140), R.range(0.25, 0.7));
        }
        for (let i = 0; i < 12; i++) ps.spawn(P.STAR, R.range(-BW, BW), -R.range(2, 40), R.range(-20, 20), -R.range(20, 70), R.range(0.5, 1), R.pick([WHITE, C[5]]), R.range(0.8, 1.8));
        for (let i = 0; i < 8; i++) {
          const s = R.sign();
          ps.spawn(P.DUST, s * R.range(4, 10), -1, s * R.range(30, 80), -R.range(3, 10), R.range(0.4, 0.7), C[2], R.range(1.5, 3));
        }
      }
      // motes rise inside the beam while it stands
      if (t > SLAM && t < LIFT + 0.2 && R.chance(0.6)) ps.spawn(P.STAR, R.range(-1.3, 1.3) * BW, -R.range(0, 118), R.range(-6, 6), -R.range(30, 90), R.range(0.4, 0.9), R.pick([WHITE, C[5], C[5], C[4]]), R.chance(0.3) ? R.range(1, 1.8) : 0.6);
      ps.update(dt);
      lights.update(dt);
    },
    drawBack(p) {
      const w = width(t), b = bottom(t);
      // the guide line before the slam, a marker on the floor
      if (t < SLAM) {
        const k = smooth(0, SLAM * 0.7, t) * (1 - smooth(SLAM - DROP, SLAM, t) * 0.5);
        for (let y = TOPY; y < -1; y += 2) p.dot(0, y + ((t * 60) | 0) % 2, C[5], k * (0.35 + 0.65 * ((y - TOPY) / -TOPY)));
        band(p, 0, 0, 10 - 4 * k, 0.2, 1, k, C, (g) => Math.sin(g) < 0);
        p.glow(0, -2, 16, C[4], 0.4 * k);
      }
      if (w <= 0.2) return;
      // the beam: a see-through column, hard bright edges, shimmering strands; its light hugs the edges so
      // whatever it writes inside stays readable
      const yEnd = t < SLAM ? TOPY + (-1 - TOPY) * ease.inCubic(clamp((t - SLAM + DROP) / DROP)) : -1 + b;
      const writing = 0, fill = 0.2;
      for (let y = TOPY; y <= yEnd; y++) {
        for (let x = Math.floor(-w); x <= Math.ceil(w); x++) {
          const q = Math.abs((x + 0.5) / w);
          if (q > 1) continue;
          if (q > 0.86) {
            p.dot(x, y, q > 0.94 && rand(x, y, (t * 30) | 0) < 0.7 ? WHITE : C[5], 1);
            continue;
          }
          const core = 1 - smooth(SLAM + 0.06, WRITE0 + 0.08, t);
          if (q < 0.7 * core) {
            // the white-hot core, with strands of colour running down it
            let hot = q < 0.35 * core;
            for (const s of strands) if (Math.abs((x + 0.5) / w - s.o * 0.6 - 0.05 * Math.sin(t * s.f * 3 + y * 0.05)) < 0.04) hot = false;
            p.px(x, y, hot ? WHITE : q < 0.5 * core ? C[6] : C[5]);
            continue;
          }
          let a = fill * (1.2 - q), c = C[4];
          for (const s of strands) if (Math.abs((x + 0.5) / w - s.o - 0.06 * Math.sin(t * s.f + s.o * 7)) < 0.045 + 0.03 * s.w) (a = 0.55 - 0.25 * writing), (c = C[5]);
          p.blend(x, y, c, a);
        }
      }
      if (yEnd > TOPY + 24)
        for (const s of [-1, 1]) p.glowLine(s * w, TOPY + 24, s * w, yEnd, 6, C[4], 0.3);
      p.glow(0, -5, w * 1.5 + 6, C[5], 0.45);
    },
    draw(p) {
      const w = width(t);
      const sk = (t - SLAM) / 0.45;
      if (sk > 0 && sk < 1) {
        const rx = 18 + 23 * ease.outCubic(sk), ry = 3 + 1.5 * sk;
        p.ellipse(0, 0.5, rx, ry, (d) => (d < 0.4 ? WHITE : d < 0.7 ? C[6] : C[5]), (d) => (1 - sk) * 1.4 * (1 - d * d));
        p.glow(0, -2, rx * 1.3, C[5], 0.5 * (1 - sk));
      }
      // the floor: a hot spot and rings at the slam
      for (let i = 0; i < 2; i++) {
        const k = (t - SLAM - 0.08 * i) / 0.5;
        if (k > 0 && k < 1) band(p, 0, 0, 8 + (i ? 28 : 44) * ease.outCubic(k), 0.2, Math.max(1, 3 * (1 - k)), 1.15 - k, C, () => true, k < 0.15);
      }
      // the beam's front edges over the character while it stands
      if (w > 0.2) {
        const yEnd = t < SLAM ? TOPY + (-1 - TOPY) * ease.inCubic(clamp((t - SLAM + DROP) / DROP)) : -1 + bottom(t);
        if (t >= SLAM && t - SLAM < 0.1) p.glow(0, -30, 56, WHITE, 0.6 * (1 - (t - SLAM) / 0.1));
      }
      ps.draw(p);
      lights.draw(p);
    },
  };
}
