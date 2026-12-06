import { make } from "./_lilcircle.js";
const R = 50, SY = 0.83;
export const meta = { name: "Lil spotlight", desc: "릴세르카 왈츠 스포트라이트 바닥", tags: ["hs"], size: [2 * R + 30, Math.round(2 * R * SY) + 120], origin: [R + 15, Math.round(R * SY) + 100], duration: 3, loop: true, fps: 10, bg: "ground",
  options: { palette: ["#2a1c08", "#5a3e10", "#9a6c18", "#d8a428", "#ffd25a", "#ffe9a8", "#fff8e6", "#ffffff"] } };
export const draw = make({ R, SY, D: 3, sym: 8, NR: 16, NS: 16, pat: [2, 4], star: 2, flake: false, column: 80, motesN: 26 });
