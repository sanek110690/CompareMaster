#!/usr/bin/env node
/**
 * Превью иконок режимов (ic_mode_*) для издания animals.
 *
 * Имитирует ModeSelectionScreen: стикер 56 dp с заливкой режима,
 * иконка 30 dp, tint = Ink (см. ModeVisuals/ModeCard).
 *
 * Запуск:  node scripts/preview-mode-icons.mjs [выходная папка]
 * Выход:   modes-animals.png / modes-classic.png — строки: стикеры режимов,
 *          зум на бумаге, мелкий ряд 22 px (масштаб таббара).
 */

import fs from "node:fs";
import path from "node:path";
import { parseVector, renderIconAlpha, writePng } from "./preview-menu-icons.mjs";

// ── Палитра ──────────────────────────────────────────────────────────────────
const PAPER = [0xf6, 0xf1, 0xe5];
const INK = [0x17, 0x15, 0x12];
const INK_FAINT = [0x8f, 0x88, 0x7b];

// Режим → цвет стикера (animals — природная гамма, classic — кислотная)
const MODES = [
  { name: "ic_mode_classic",   animals: [0x6d, 0xbe, 0x45], classic: [0xff, 0xd2, 0x3f] },
  { name: "ic_mode_time",      animals: [0x3f, 0xb8, 0xaf], classic: [0x3e, 0xe0, 0xd5] },
  { name: "ic_mode_survival",  animals: [0xff, 0x4b, 0x4b], classic: [0xff, 0x4b, 0x4b] },
  { name: "ic_mode_perfect",   animals: [0x3d, 0xdc, 0x5c], classic: [0x3d, 0xdc, 0x5c] },
  { name: "ic_mode_journey",   animals: [0x8b, 0x7b, 0xd8], classic: [0x9b, 0x6b, 0xff] },
  { name: "ic_mode_all_in",    animals: [0xde, 0x6b, 0x48], classic: [0xff, 0x6b, 0x9d] },
  { name: "ic_mode_duel",      animals: [0xe9, 0x8a, 0x2b], classic: [0xea, 0x58, 0x0c] },
];

// ── Хелперы композиции (локальные, т.к. buildSheet в menu-скрипте частный) ──
function downsample(buf, size, factor) {
  const small = Math.floor(size / factor); // целый размер: дробные индексы в typed array теряются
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

function pasteIcon(scene, sceneW, alpha, iw, tint, ox, oy) {
  // Только целые оффсеты: при k = n + 0.5 запись k*4 остаётся целой, но
  // компоненты RGBA сдвигаются на 2 байта — иконка рисуется «зелёным призраком».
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

function fillBg(scene, w, h, color) {
  for (let k = 0; k < w * h; k++) {
    scene[k * 4] = color[0]; scene[k * 4 + 1] = color[1]; scene[k * 4 + 2] = color[2]; scene[k * 4 + 3] = 255;
  }
}

// ── Сборка листа ─────────────────────────────────────────────────────────────
const SS = 4;
const ZOOM = 200;              // крупный ряд
const CHIP = 88;               // стикер 56 dp ≈ 88 px при ×1.6
const ICON_IN_CHIP = 48;       // 30 dp иконки внутри 56 dp стикера
const SMALL = 22;              // масштаб иконок поменьше
const COLS = MODES.length;
const CELL = CHIP + 10;

function buildSheet(flavorDir, colorKey, outFile) {
  // Рендер иконок: зум, «иконка в стикере» (ICON_IN_CHIP), мелкий ряд
  const zoomBufs = [];
  const chipBufs = [];
  const smallBufs = [];
  for (const mode of MODES) {
    const alpha = renderIconAlpha(parseVector(path.join(flavorDir, `${mode.name}.xml`)), 24, ZOOM * SS);
    zoomBufs.push(downsample(alpha, ZOOM * SS, SS));
    const mid = downsample(alpha, ZOOM * SS, Math.round((ZOOM * SS) / ICON_IN_CHIP));
    chipBufs.push(mid);
    smallBufs.push(downsample(mid.buf, mid.size, 2));
  }

  // Ширину задаёт ряд зума (200px на иконку), стикеры и мелкий ряд центрируются
  const zoomPitch = ZOOM + 12;
  const zoomTotal = COLS * zoomPitch;
  const chipsTotal = COLS * CELL;
  const width = 12 * 2 + zoomTotal;
  const height = 12 + (CELL + 8) + (ZOOM + 8) + (SMALL + 8) + 12;
  const scene = Buffer.alloc(width * height * 4);
  fillBg(scene, width, height, PAPER);

  // Ряд 1: стикеры режимов (как ModeCard: скругление 16, иконка Ink)
  let y = 12;
  const chipsX = 12 + Math.floor((zoomTotal - chipsTotal) / 2);
  MODES.forEach((mode, i) => {
    const cx = chipsX + i * CELL + 5;
    const chip = roundedRectAlpha(width, cx, y, CHIP, CHIP, 16);
    for (let k = 0; k < width * height; k++) {
      const a = chip[k];
      if (a <= 0.001) continue;
      const base = k * 4;
      scene[base + 0] = Math.round(mode[colorKey][0] * a + scene[base + 0] * (1 - a));
      scene[base + 1] = Math.round(mode[colorKey][1] * a + scene[base + 1] * (1 - a));
      scene[base + 2] = Math.round(mode[colorKey][2] * a + scene[base + 2] * (1 - a));
      scene[base + 3] = 255;
    }
    const { buf, size } = chipBufs[i];
    pasteIcon(scene, width, buf, size, INK, cx + (CHIP - size) / 2, y + (CHIP - size) / 2);
  });
  y += CELL + 8;

  // Ряд 2: зум на бумаге (Ink)
  MODES.forEach((mode, i) => {
    const { buf, size } = zoomBufs[i];
    pasteIcon(scene, width, buf, size, INK, 12 + i * zoomPitch + 6, y + 4);
  });
  y += ZOOM + 8;

  // Ряд 3: мелкий ряд 22 px (InkFaint) — проверка читаемости
  MODES.forEach((mode, i) => {
    const { buf, size } = smallBufs[i];
    pasteIcon(scene, width, buf, size, INK_FAINT, chipsX + i * CELL + 5 + (CHIP - size) / 2, y + 4);
  });

  fs.mkdirSync(path.dirname(outFile), { recursive: true });
  writePng(outFile, width, height, scene);
  console.log("OK", outFile, `${width}x${height}`);
}

const outDir = process.argv[2] ?? "build/icon-preview";
buildSheet("app/src/animals/res/drawable", "animals", path.join(outDir, "modes-animals.png"));
buildSheet("app/src/main/res/drawable", "classic", path.join(outDir, "modes-classic.png"));
