// hell survive용 pixelfx 이펙트 내보내기: 정해 둔 시간 구간만 프레임으로 잘라 raw RGBA로 저장
import { loadEffect, renderFrames } from "../pixelfx/tools/lib/fxlib.mjs";
import { PAL } from "../pixelfx/src/core/color.js";
import { writeFileSync, mkdirSync } from "node:fs";
const RAW = process.argv[3] || "/root/ext/hsfx/raw";
const SPECS = JSON.parse(process.argv[2] ? (await import("node:fs")).readFileSync(process.argv[2], "utf8") : "[]");
mkdirSync(RAW, { recursive: true });
const pal = v => typeof v === "string" && v.startsWith("PAL.") ? PAL[v.slice(4)] : v;
const out = [];
for (const s of SPECS) {
  const fx = await loadEffect(s.id);
  const o = {}; for (const [k, v] of Object.entries(s.opts || {})) o[k] = pal(v);
  const r = renderFrames(fx, { fps: s.fps || 20, actor: false, bg: "none", margin: s.margin ?? 60, options: o, seed: s.seed });
  const [OX, OY] = fx.meta.origin, m = r.margin;
  const fr = r.frames.filter(f => f.t >= (s.t0 || 0) - 1e-6 && f.t <= (s.t1 ?? 99) + 1e-6);
  let x0 = r.w, y0 = r.h, x1 = -1, y1 = -1;
  for (const f of fr) for (let y = 0; y < r.h; y++) for (let x = 0; x < r.w; x++) if (f.clear[(y * r.w + x) * 4 + 3] > 6) { if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y; }
  const w = x1 - x0 + 1, h = y1 - y0 + 1, buf = Buffer.alloc(w * h * 4 * fr.length);
  fr.forEach((f, i) => { for (let y = 0; y < h; y++) Buffer.from(f.clear.buffer).copy(buf, (i * h + y) * w * 4, ((y + y0) * r.w + x0) * 4, ((y + y0) * r.w + x1 + 1) * 4); });
  writeFileSync(`${RAW}/${s.name}.rgba`, buf);
  out.push({ im: s.im, name: s.name, w, h, n: fr.length, ox: OX + m - x0, oy: OY + m - y0, fps: s.fps || 20 });
  console.log(s.name, s.id, w + "x" + h, fr.length + "f");
}
writeFileSync(`${RAW}/meta.json`, JSON.stringify(out));
