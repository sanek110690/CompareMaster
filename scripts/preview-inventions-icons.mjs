#!/usr/bin/env node
// Временное превью индустриальных иконок inventions (меню + режимы).
// 1) крупный лист 128px — форма арта;
// 2) лист реальных размеров: 22px (таббар) и 30px (иконка режима), увеличены nearest ×6.
import fs from "node:fs";
import path from "node:path";
import { parseVector, renderIconAlpha, writePng } from "./preview-menu-icons.mjs";

const PAPER = [0xf2, 0xe8, 0xd5];
const INK = [0x1a, 0x1a, 0x1a];
const DIR = "app/src/inventions/res/drawable";
const ICONS = [
  "ic_menu_play", "ic_menu_statistics", "ic_menu_achievements", "ic_menu_settings",
  "ic_mode_classic", "ic_mode_time", "ic_mode_survival", "ic_mode_perfect",
  "ic_mode_journey", "ic_mode_all_in", "ic_mode_duel",
];

const SS = 6;

function makeCanvas(w, h) {
  const buf = Buffer.alloc(w * h * 4);
  for (let k = 0; k < w * h; k++) {
    buf[k * 4] = PAPER[0]; buf[k * 4 + 1] = PAPER[1]; buf[k * 4 + 2] = PAPER[2]; buf[k * 4 + 3] = 255;
  }
  return buf;
}

function pasteAlpha(canvas, W, alpha, size, ox, oy) {
  for (let y = 0; y < size; y++) for (let x = 0; x < size; x++) {
    const a = alpha[y * size + x];
    if (a <= 0.001) continue;
    const px = ox + x, py = oy + y;
    if (px < 0 || py < 0 || px >= W) continue;
    const k = (py * W + px) * 4;
    canvas[k] = Math.round(INK[0] * a + canvas[k] * (1 - a));
    canvas[k + 1] = Math.round(INK[1] * a + canvas[k + 1] * (1 - a));
    canvas[k + 2] = Math.round(INK[2] * a + canvas[k + 2] * (1 - a));
    canvas[k + 3] = 255;
  }
}

// Рендер в size px с суперсэмплингом SS (имитация растеризации Android).
function renderAt(items, size) {
  const big = renderIconAlpha(items, 24, size * SS);
  const out = new Float32Array(size * size);
  for (let y = 0; y < size; y++) for (let x = 0; x < size; x++) {
    let s = 0;
    for (let dy = 0; dy < SS; dy++) for (let dx = 0; dx < SS; dx++) {
      s += big[(y * SS + dy) * size * SS + x * SS + dx];
    }
    out[y * size + x] = s / (SS * SS);
  }
  return out;
}

const parsed = ICONS.map((name) => parseVector(path.join(DIR, `${name}.xml`)));

// ── Лист 1: крупные иконки ───────────────────────────────────────────────────
{
  const COLS = 6, CELL = 150, ICON = 128;
  const rows = Math.ceil(ICONS.length / COLS);
  const W = COLS * CELL, H = rows * CELL;
  const canvas = makeCanvas(W, H);
  ICONS.forEach((_, i) => {
    const alpha = renderAt(parsed[i], ICON);
    const cx = (i % COLS) * CELL + (CELL - ICON) / 2;
    const cy = Math.floor(i / COLS) * CELL + (CELL - ICON) / 2;
    pasteAlpha(canvas, W, alpha, ICON, Math.round(cx), Math.round(cy));
  });
  fs.mkdirSync("build/icon-preview", { recursive: true });
  writePng("build/icon-preview/inventions-icons.png", W, H, canvas);
  console.log("OK build/icon-preview/inventions-icons.png", `${W}x${H}`);
}

// ── Лист 2: реальные размеры (22 px таббар, 30 px стикер режима), nearest ×6 ──
{
  const ZOOM = 6;
  const SIZES = [22, 30];
  const CELL = 40 * ZOOM;
  const rowsPerSize = ICONS.length;
  const W = SIZES.length * CELL;
  const H = rowsPerSize * CELL;
  const canvas = makeCanvas(W, H);
  SIZES.forEach((size, si) => {
    ICONS.forEach((_, i) => {
      const small = renderAt(parsed[i], size);
      // nearest upscale
      const up = new Float32Array(size * ZOOM * size * ZOOM);
      for (let y = 0; y < size * ZOOM; y++) for (let x = 0; x < size * ZOOM; x++) {
        up[y * size * ZOOM + x] = small[Math.floor(y / ZOOM) * size + Math.floor(x / ZOOM)];
      }
      const side = size * ZOOM;
      const ox = si * CELL + (CELL - side) / 2;
      const oy = i * CELL + (CELL - side) / 2;
      pasteAlpha(canvas, W, up, side, Math.round(ox), Math.round(oy));
    });
  });
  writePng("build/icon-preview/inventions-icons-small.png", W, H, canvas);
  console.log("OK build/icon-preview/inventions-icons-small.png", `${W}x${H}`, "left=22px right=30px");
}
