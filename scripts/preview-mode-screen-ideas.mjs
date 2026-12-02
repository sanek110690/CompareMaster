#!/usr/bin/env node
/**
 * Макеты экрана выбора режима (три направления дизайна) для animals.
 *
 * Рендерит три «телефона» 340x720 в один лист: реальные иконки и палитра
 * издания, текст — плейсхолдер-полосы. Цель — сравнить композицию,
 * а не пиксельную точность.
 *
 * Запуск: node scripts/preview-mode-screen-ideas.mjs [выходной файл]
 */

import fs from "node:fs";
import path from "node:path";
import { parseVector, renderIconAlpha, writePng } from "./preview-menu-icons.mjs";

// ── Палитра animals ──────────────────────────────────────────────────────────
const PAPER = [0xf6, 0xf1, 0xe5];
const PAPER_DARK = [0xea, 0xe3, 0xd0];
const CARD = [0xff, 0xff, 0xff];
const INK = [0x17, 0x15, 0x12];
const HONEY = [0xe9, 0x8a, 0x2b]; // accent_orange
const GREEN_BRIGHT = [0x3d, 0xdc, 0x5c]; // difficulty_easy / perfect

const MODES = [
  { key: "classic", color: [0x6d, 0xbe, 0x45], icon: "ic_mode_classic" },
  { key: "time", color: [0x3f, 0xb8, 0xaf], icon: "ic_mode_time" },
  { key: "survival", color: [0xff, 0x4b, 0x4b], icon: "ic_mode_survival" },
  { key: "perfect", color: [0x3d, 0xdc, 0x5c], icon: "ic_mode_perfect" },
  { key: "journey", color: [0x8b, 0x7b, 0xd8], icon: "ic_mode_journey" },
  { key: "all_in", color: [0xde, 0x6b, 0x48], icon: "ic_mode_all_in" },
];

const SS = 4;

// ── Низкоуровневое рисование ────────────────────────────────────────────────
function newScene(w, h, bg = PAPER) {
  const buf = Buffer.alloc(w * h * 4);
  for (let k = 0; k < w * h; k++) {
    buf[k * 4] = bg[0]; buf[k * 4 + 1] = bg[1]; buf[k * 4 + 2] = bg[2]; buf[k * 4 + 3] = 255;
  }
  return { buf, w, h };
}

function blend(s, px, py, color, a) {
  if (a <= 0.001) return;
  const k = (py * s.w + px) * 4;
  s.buf[k] = Math.round(color[0] * a + s.buf[k] * (1 - a));
  s.buf[k + 1] = Math.round(color[1] * a + s.buf[k + 1] * (1 - a));
  s.buf[k + 2] = Math.round(color[2] * a + s.buf[k + 2] * (1 - a));
  s.buf[k + 3] = 255;
}

function rr(s, x, y, w, h, rad, color, a = 1) {
  x = Math.round(x); y = Math.round(y);
  for (let py = Math.max(0, y); py < Math.min(s.h, y + h); py++) {
    for (let px = Math.max(0, x); px < Math.min(s.w, x + w); px++) {
      const qx = Math.max(x + rad - px, px - (x + w - rad), 0);
      const qy = Math.max(y + rad - py, py - (y + h - rad), 0);
      if (qx * qx + qy * qy <= rad * rad) blend(s, px, py, color, a);
    }
  }
}

function circle(s, cx, cy, r, color, a = 1) {
  for (let py = Math.max(0, Math.floor(cy - r)); py <= Math.min(s.h - 1, Math.ceil(cy + r)); py++) {
    for (let px = Math.max(0, Math.floor(cx - r)); px <= Math.min(s.w - 1, Math.ceil(cx + r)); px++) {
      const dx = px + 0.5 - cx, dy = py + 0.5 - cy;
      if (dx * dx + dy * dy <= r * r) blend(s, px, py, color, a);
    }
  }
}

function ring(s, cx, cy, r, width, color, a = 1) {
  for (let py = Math.max(0, Math.floor(cy - r - width)); py <= Math.min(s.h - 1, Math.ceil(cy + r + width)); py++) {
    for (let px = Math.max(0, Math.floor(cx - r - width)); px <= Math.min(s.w - 1, Math.ceil(cx + r + width)); px++) {
      const d = Math.hypot(px + 0.5 - cx, py + 0.5 - cy);
      if (Math.abs(d - r) <= width / 2) blend(s, px, py, color, a);
    }
  }
}

/** Треугольник-«шеррон вправо» (плейсхолдер стрелки). */
function chevron(s, cx, cy, r, color, a = 1) {
  for (let py = Math.floor(cy - r); py <= Math.ceil(cy + r); py++) {
    for (let px = Math.floor(cx - r); px <= Math.ceil(cx + r); px++) {
      const dx = px + 0.5 - cx, dy = py + 0.5 - cy;
      if (dx >= -r / 2 && dx <= r / 2 && Math.abs(dy) <= r / 2 - Math.abs(dx)) blend(s, px, py, color, a);
    }
  }
}

/** Бар-плейсхолдер текста. */
function bar(s, x, y, w, h, color, a = 1) {
  rr(s, x, y, w, h, h / 2, color, a);
}

/** Мягкая тень (имитация blur-тени мягкого профиля). */
function softShadow(s, x, y, w, h, rad) {
  rr(s, x, y + 3, w, h, rad + 2, INK, 0.13);
}

// ── Иконки ───────────────────────────────────────────────────────────────────
const DRAWABLE = "app/src/animals/res/drawable";
const cache = new Map();

function getIcon(name, px) {
  const key = `${name}_${px}`;
  if (cache.has(key)) return cache.get(key);
  const alpha = renderIconAlpha(parseVector(path.join(DRAWABLE, `${name}.xml`)), 24, px * SS);
  const small = Math.floor((px * SS) / SS);
  const out = new Float32Array(small * small);
  for (let y = 0; y < small; y++) {
    for (let x = 0; x < small; x++) {
      let sum = 0;
      for (let d = 0; d < SS; d++) {
        for (let dx = 0; dx < SS; dx++) sum += alpha[(y * SS + d) * px * SS + x * SS + dx];
      }
      out[y * small + x] = sum / (SS * SS);
    }
  }
  const icon = { buf: out, size: small };
  cache.set(key, icon);
  return icon;
}

function paste(s, icon, tint, ox, oy) {
  ox = Math.round(ox); oy = Math.round(oy);
  for (let y = 0; y < icon.size; y++) {
    for (let x = 0; x < icon.size; x++) {
      const a = icon.buf[y * icon.size + x];
      if (a <= 0.01) continue;
      blend(s, ox + x, oy + y, tint, a);
    }
  }
}

/** Мини-колесо фортуны. */
function wheel(s, cx, cy, R) {
  const colors = [MODES[0].color, MODES[5].color, MODES[1].color, MODES[4].color, HONEY, GREEN_BRIGHT];
  const sweep = (Math.PI * 2) / colors.length;
  for (let py = Math.floor(cy - R); py <= Math.ceil(cy + R); py++) {
    for (let px = Math.floor(cx - R); px <= Math.ceil(cx + R); px++) {
      const dx = px + 0.5 - cx, dy = py + 0.5 - cy;
      const d = Math.hypot(dx, dy);
      if (d > R) continue;
      let ang = Math.atan2(dy, dx) + Math.PI;
      const idx = Math.min(colors.length - 1, Math.floor(ang / sweep));
      blend(s, px, py, colors[idx], 1);
    }
  }
  ring(s, cx, cy, R - 0.75, 1.5, INK);
  circle(s, cx, cy, 3.5, INK);
}

// ── Общие элементы ───────────────────────────────────────────────────────────
function header(s) {
  // Назад + заголовок
  softShadow(s, 16, 14, 34, 34, 17);
  circle(s, 33, 31, 17, CARD);
  chevron(s, 30, 31, 4, INK, 0.55);
  chevron(s, 35, 31, 4, INK, 0.55);
  bar(s, 62, 25, 170, 12, INK, 0.85);
}

function dailyBanner(s, y, h = 52) {
  softShadow(s, 16, y, 308, h, 14);
  rr(s, 16, y, 308, h, 14, MODES[0].color);
  paste(s, getIcon("ic_mode_classic", 20), CARD, 32, y + (h - 20) / 2);
  bar(s, 62, y + 12, 110, 9, CARD, 0.95);
  bar(s, 62, y + 29, 170, 6, CARD, 0.6);
  chevron(s, 306, y + h / 2, 4, CARD, 0.9);
}

function wheelBanner(s, y, h = 52) {
  softShadow(s, 16, y, 308, h, 14);
  rr(s, 16, y, 308, h, 14, CARD);
  wheel(s, 44, y + h / 2, 15);
  bar(s, 70, y + 11, 90, 9, INK, 0.85);
  bar(s, 70, y + 28, 160, 6, INK, 0.35);
  chevron(s, 306, y + h / 2, 4, INK, 0.4);
}

function difficultyCard(s, y, h = 44) {
  softShadow(s, 16, y, 308, h, 14);
  rr(s, 16, y, 308, h, 14, CARD);
  bar(s, 32, y + 15, 70, 9, INK, 0.85);
  bar(s, 108, y + 15, 46, 9, MODES[1].color, 0.9);
  bar(s, 160, y + 16, 90, 7, INK, 0.3);
  chevron(s, 306, y + h / 2, 4, INK, 0.4);
}

/** Ряд чипов сложности (5 штук, первый выбран). */
function difficultyChips(s, y, h = 28) {
  let x = 16;
  const widths = [64, 50, 56, 60, 58];
  for (let i = 0; i < 5; i++) {
    const w = widths[i];
    if (i === 0) {
      rr(s, x, y, w, h, h / 2, MODES[0].color);
      bar(s, x + (w - 30) / 2, y + h / 2 - 3.5, 30, 7, INK, 0.85);
    } else {
      rr(s, x, y, w, h, h / 2, PAPER_DARK);
      bar(s, x + (w - 26) / 2, y + h / 2 - 3.5, 26, 7, INK, 0.4);
    }
    x += w + 8;
  }
}

// ── Вариант A: цветные «вывески» ─────────────────────────────────────────────
function screenA() {
  const s = newScene(340, 720);
  header(s);
  dailyBanner(s, 60);
  wheelBanner(s, 120);
  difficultyCard(s, 180);

  let y = 236;
  for (const m of MODES) {
    softShadow(s, 16, y, 308, 60, 16);
    rr(s, 16, y, 308, 60, 16, m.color);
    paste(s, getIcon(m.icon, 32), CARD, 32, y + 14);
    bar(s, 80, y + 16, 84, 9, CARD, 0.95);
    bar(s, 80, y + 33, 140, 6, CARD, 0.6);
    circle(s, 300, y + 30, 13, CARD, 0.22);
    chevron(s, 300, y + 30, 4, CARD, 0.9);
    y += 70;
  }
  return s;
}

// ── Вариант B: бенто-сетка ───────────────────────────────────────────────────
function screenB() {
  const s = newScene(340, 720);
  header(s);
  dailyBanner(s, 60, 50);
  wheelBanner(s, 118, 50);
  difficultyChips(s, 178);

  // Плитки 2x2: classic, time / survival, perfect
  const tile = (x, y, w, h, m) => {
    softShadow(s, x, y, w, h, 18);
    rr(s, x, y, w, h, 18, CARD);
    circle(s, x + 42, y + 42, 26, m.color);
    paste(s, getIcon(m.icon, 26), CARD, x + 42 - 13, y + 42 - 13);
    bar(s, x + 16, y + 80, 64, 8, INK, 0.85);
    bar(s, x + 16, y + 94, Math.min(w - 32, 116), 6, INK, 0.3);
  };
  tile(16, 214, 148, 112, MODES[0]);
  tile(176, 214, 148, 112, MODES[1]);
  tile(16, 336, 148, 112, MODES[2]);
  tile(176, 336, 148, 112, MODES[3]);

  // Путешествие и Ва-банк — широкие горизонтальные плитки
  const wide = (y, m, w) => {
    softShadow(s, 16, y, w, 60, 18);
    rr(s, 16, y, w, 60, 18, CARD);
    circle(s, 46, y + 30, 22, m.color);
    paste(s, getIcon(m.icon, 22), CARD, 24, y + 8);
    bar(s, 80, y + 16, 84, 9, INK, 0.85);
    bar(s, 80, y + 33, 180, 6, INK, 0.3);
    chevron(s, 306, y + 30, 4, INK, 0.4);
  };
  wide(458, MODES[4], 308);
  wide(528, MODES[5], 308);
  return s;
}

// ── Вариант C: карусель-«герой» ──────────────────────────────────────────────
function screenC() {
  const s = newScene(340, 720);
  header(s);

  // Большая карточка текущего режима
  const hero = MODES[0];
  softShadow(s, 16, 64, 308, 330, 24);
  rr(s, 16, 64, 308, 330, 24, hero.color);
  paste(s, getIcon(hero.icon, 120), CARD, 110, 84);
  bar(s, 100, 222, 140, 11, CARD, 0.95);
  bar(s, 70, 246, 200, 7, CARD, 0.65);
  bar(s, 95, 260, 150, 7, CARD, 0.65);
  rr(s, 95, 316, 150, 40, 20, CARD);
  bar(s, 135, 331, 70, 9, INK, 0.85);

  // Точки-страницы
  let dx = 170 - (6 * 14 - 14) / 2 + 2;
  for (let i = 0; i < 6; i++) {
    circle(s, dx, 416, i === 0 ? 5 : 3.5, INK, i === 0 ? 1 : 0.18);
    dx += 14;
  }

  // Полоска остальных режимов
  let x = 340 / 2 - (6 * 44 + 5 * 12) / 2 + 2;
  for (const m of MODES) {
    const active = m === hero;
    if (active) {
      circle(s, x + 22, 466, 22, m.color);
      paste(s, getIcon(m.icon, 22), CARD, x + 11, 455);
    } else {
      softShadow(s, x, 444, 44, 44, 22);
      circle(s, x + 22, 466, 22, CARD);
      paste(s, getIcon(m.icon, 20), INK, x + 12, 456);
    }
    x += 56;
  }

  dailyBanner(s, 512, 48);
  wheelBanner(s, 568, 48);
  difficultyChips(s, 628);
  return s;
}

// ── Сборка листа ─────────────────────────────────────────────────────────────
const GAP = 20;
const phones = [screenA(), screenB(), screenC()];
const width = GAP + phones.length * (340 + GAP);
const height = 720 + 2 * GAP;
const sheet = newScene(width, height, PAPER_DARK);
phones.forEach((p, i) => {
  const ox = GAP + i * (340 + GAP);
  for (let y = 0; y < 720; y++) {
    for (let x = 0; x < 340; x++) {
      const from = (y * 340 + x) * 4;
      const to = ((y + GAP) * width + ox + x) * 4;
      sheet.buf[to] = p.buf[from];
      sheet.buf[to + 1] = p.buf[from + 1];
      sheet.buf[to + 2] = p.buf[from + 2];
    }
  }
});

const out = process.argv[2] ?? "build/mode-screen-ideas.png";
fs.mkdirSync(path.dirname(out), { recursive: true });
writePng(out, width, height, sheet.buf);
console.log("OK", out, `${width}x${height}`);
