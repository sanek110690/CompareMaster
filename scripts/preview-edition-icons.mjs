#!/usr/bin/env node
/**
 * Превью изданических иконок (переопределённых во flavor'ах):
 *  - famous: все 7 ic_mode_* — плитки палитры famous с белой иконкой
 *    (как на экране режимов), zoom на бумаге (Ink), мелкий ряд 22 px;
 *  - animals: 4 утилитарные иконки (ic_daily_flame, ic_combo_flame,
 *    ic_freeze, ic_phone) — zoom с контекстным tint + реальный масштаб
 *    (чипы комбо/подсказок, карточка результата дня).
 *
 * Запуск: node scripts/preview-edition-icons.mjs
 * Выход:  build/icon-preview/modes-famous.png, small-animals.png
 */

import fs from "node:fs";
import path from "node:path";
import { parseVector, renderIconAlpha, writePng } from "./preview-menu-icons.mjs";

// ── Палитра ──────────────────────────────────────────────────────────────────
const PAPER = [0xf6, 0xf1, 0xe5];
const INK = [0x17, 0x15, 0x12];
const INK_FAINT = [0x8f, 0x88, 0x7b];
const WHITE = [0xff, 0xff, 0xff];
const ANIMALS_ORANGE = [0xe9, 0x8a, 0x2b]; // animals accent_orange

// Плитки режимов famous (res/values/colors.xml flavor'а)
const FAMOUS_MODES = [
  { name: "ic_mode_classic",  color: [0xf2, 0xb9, 0x0d] },
  { name: "ic_mode_time",     color: [0x3d, 0x6b, 0xff] },
  { name: "ic_mode_survival", color: [0xe2, 0x3b, 0x2e] },
  { name: "ic_mode_perfect",  color: [0x37, 0xa8, 0x52] },
  { name: "ic_mode_journey",  color: [0x7b, 0x2f, 0xbf] },
  { name: "ic_mode_all_in",   color: [0xef, 0x47, 0x6f] },
  { name: "ic_mode_duel",     color: [0xcd, 0x7f, 0x32] },
];

// ── Хелперы листа (копии из preview-mode-icons.mjs, там не экспортируются) ───
function downsample(buf, size, factor) {
  const small = Math.floor(size / factor); // целый размер: дробные индексы теряются
  const out = new Float32Array(small * small);
  for (let y = 0; y < small; y++) {
    for (let x = 0; x < small; x++) {
      let sum = 0;
      for (let dy = 0; dy < factor; dy++) {
        for (let dx = 0; dx < factor; dx++) {
          sum += buf[(y * factor + dy) * size + x * factor + dx];
        }
      }
      out[y * small + x] = sum / (factor * factor);
    }
  }
  return { buf: out, size: small };
}

function roundedRectAlpha(size, x, y, w, h, r) {
  const a = new Float32Array(size * size);
  for (let py = 0; py < size; py++) {
    for (let px = 0; px < size; px++) {
      const qx = Math.max(x + r - px, px - (x + w - r), 0);
      const qy = Math.max(y + r - py, py - (y + h - r), 0);
      a[py * size + px] = qx * qx + qy * qy <= r * r ? 1 : (px > x && px < x + w && py > y && py < y + h ? 1 : 0);
    }
  }
  return a;
}

function fillBg(scene, w, h, color) {
  for (let k = 0; k < w * h; k++) {
    scene[k * 4] = color[0]; scene[k * 4 + 1] = color[1]; scene[k * 4 + 2] = color[2]; scene[k * 4 + 3] = 255;
  }
}

function pasteIcon(scene, sceneW, alpha, iw, tint, ox, oy) {
  ox = Math.round(ox);
  oy = Math.round(oy);
  for (let y = 0; y < iw; y++) {
    for (let x = 0; x < iw; x++) {
      const a = alpha[y * iw + x];
      if (a <= 0.001) continue;
      const k = (oy + y) * sceneW + ox + x;
      scene[k * 4 + 0] = Math.round(tint[0] * a + scene[k * 4 + 0] * (1 - a));
      scene[k * 4 + 1] = Math.round(tint[1] * a + scene[k * 4 + 1] * (1 - a));
      scene[k * 4 + 2] = Math.round(tint[2] * a + scene[k * 4 + 2] * (1 - a));
      scene[k * 4 + 3] = 255;
    }
  }
}

function pasteMask(scene, sceneW, mask, color) {
  for (let k = 0; k < sceneW * sceneW; k++) {
    const a = mask[k];
    if (a <= 0.001) continue;
    scene[k * 4 + 0] = Math.round(color[0] * a + scene[k * 4 + 0] * (1 - a));
    scene[k * 4 + 1] = Math.round(color[1] * a + scene[k * 4 + 1] * (1 - a));
    scene[k * 4 + 2] = Math.round(color[2] * a + scene[k * 4 + 2] * (1 - a));
    scene[k * 4 + 3] = 255;
  }
}

// Плитка с обводкой (нео-брутализм): внешний контур Ink, внутренняя заливка
function pasteOutlinedTile(scene, sceneW, x, y, w, h, r, fill) {
  pasteMask(scene, sceneW, roundedRectAlpha(sceneW, x, y, w, h, r), INK);
  pasteMask(scene, sceneW, roundedRectAlpha(sceneW, x + 3, y + 3, w - 6, h - 6, Math.max(2, r - 2)), fill);
}

const SS = 4;

// Рендер иконки в точный размер px (суперсэмплинг ×SS)
function render(name, px, dir) {
  const alpha = renderIconAlpha(parseVector(path.join(dir, `${name}.xml`)), 24, px * SS);
  return downsample(alpha, px * SS, SS);
}

// ── Лист 1: famous, режимы ───────────────────────────────────────────────────
function buildFamousSheet(outFile) {
  const ZOOM = 200;        // крупный план (Ink на бумаге)
  const CHIP = 88;         // плитка 56 dp ≈ 88 px
  const ICON_IN_CHIP = 48; // 30 dp в плитке 56 dp
  const SMALL = 22;        // мелкий ряд
  const dir = "app/src/famous/res/drawable";

  const modes = FAMOUS_MODES.map((m) => ({
    ...m,
    zoom: render(m.name, ZOOM, dir),
    chip: render(m.name, ICON_IN_CHIP, dir),
    small: render(m.name, SMALL, dir),
  }));

  const COLS = modes.length;
  const zoomPitch = ZOOM + 12;
  const chipPitch = CHIP + 10;
  const width = 24 + COLS * zoomPitch;
  const height = 12 + (chipPitch + 8) + (ZOOM + 8) + (SMALL + 8) + 12;
  const scene = Buffer.alloc(width * height * 4);
  fillBg(scene, width, height, PAPER);

  // Ряд 1: плитки режимов — белая иконка на цвете (как ModeCard)
  let y = 12;
  const chipsX = 12 + Math.floor((width - 24 - COLS * chipPitch) / 2);
  modes.forEach((m, i) => {
    const cx = chipsX + i * chipPitch;
    pasteMask(scene, width, roundedRectAlpha(width, cx, y, CHIP, CHIP, 16), m.color);
    pasteIcon(scene, width, m.chip.buf, m.chip.size, WHITE, cx + (CHIP - m.chip.size) / 2, y + (CHIP - m.chip.size) / 2);
  });
  y += chipPitch + 8;

  // Ряд 2: zoom на бумаге (Ink) — читаемость силуэта без цвета
  modes.forEach((m, i) => {
    pasteIcon(scene, width, m.zoom.buf, m.zoom.size, INK, 12 + i * zoomPitch + 6, y + 4);
  });
  y += ZOOM + 8;

  // Ряд 3: мелкий ряд 22 px (InkFaint) — предел читаемости
  modes.forEach((m, i) => {
    pasteIcon(scene, width, m.small.buf, m.small.size, INK_FAINT, chipsX + i * chipPitch + (CHIP - m.small.size) / 2, y + 4);
  });

  fs.mkdirSync(path.dirname(outFile), { recursive: true });
  writePng(outFile, width, height, scene);
  console.log("OK", outFile, `${width}x${height}`);
}

// ── Лист 2: animals, утилитарные иконки ──────────────────────────────────────
function buildAnimalsSheet(outFile) {
  const ZOOM = 168;
  const dir = "app/src/animals/res/drawable";
  // Порядок и контекстные tint (как в приложении)
  const icons = [
    { name: "ic_daily_flame", tint: ANIMALS_ORANGE }, // шторка дня: оранжевый
    { name: "ic_combo_flame", tint: INK },            // комбо-чип: Ink
    { name: "ic_freeze",      tint: INK },            // подсказки: Ink
    { name: "ic_phone",       tint: INK },
  ].map((i) => ({ ...i, zoom: render(i.name, ZOOM, dir) }));

  const pitch = ZOOM + 12;
  const width = 24 + icons.length * pitch;
  const ROW2 = 160;
  const height = 12 + ZOOM + 16 + ROW2 + 12;
  const scene = Buffer.alloc(width * height * 4);
  fillBg(scene, width, height, PAPER);

  const center = (i) => 12 + i * pitch + pitch / 2;

  // Ряд 1: zoom с контекстным tint
  icons.forEach((ic, i) => {
    pasteIcon(scene, width, ic.zoom.buf, ic.zoom.size, ic.tint, 12 + i * pitch + 6, 12);
  });

  // Ряд 2: реальный масштаб и контекст
  const y = 12 + ZOOM + 16;

  // ic_daily_flame: карточка результата дня, иконка 44 dp (≈115 px)
  {
    const card = 150, cx = center(0) - card / 2;
    pasteOutlinedTile(scene, width, cx, y + 5, card, card, 20, PAPER);
    const icon = render("ic_daily_flame", 115, dir);
    pasteIcon(scene, width, icon.buf, icon.size, ANIMALS_ORANGE, center(0) - icon.size / 2, y + 5 + (card - icon.size) / 2);
  }

  // ic_combo_flame: оранжевый чип с Ink-обводкой, иконка 14 dp (≈37 px)
  {
    const chipW = 96, chipH = 48, cx = center(1) - chipW / 2, cy = y + (ROW2 - chipH) / 2;
    pasteOutlinedTile(scene, width, cx, cy, chipW, chipH, 14, ANIMALS_ORANGE);
    const icon = render("ic_combo_flame", 37, dir);
    pasteIcon(scene, width, icon.buf, icon.size, INK, center(1) - icon.size / 2, cy + (chipH - icon.size) / 2);
  }

  // ic_freeze / ic_phone: чипы подсказок на бумаге, иконка 18 dp (≈47 px)
  [2, 3].forEach((i) => {
    const chip = 72, cx = center(i) - chip / 2, cy = y + (ROW2 - chip) / 2;
    pasteOutlinedTile(scene, width, cx, cy, chip, chip, 16, PAPER);
    const icon = render(icons[i].name, 47, dir);
    pasteIcon(scene, width, icon.buf, icon.size, INK, center(i) - icon.size / 2, cy + (chip - icon.size) / 2);
  });

  fs.mkdirSync(path.dirname(outFile), { recursive: true });
  writePng(outFile, width, height, scene);
  console.log("OK", outFile, `${width}x${height}`);
}

const outDir = process.argv[2] ?? "build/icon-preview";
buildFamousSheet(path.join(outDir, "modes-famous.png"));
buildAnimalsSheet(path.join(outDir, "small-animals.png"));
