#!/usr/bin/env node
/**
 * Превью иконок главного меню (ic_menu_*) по изданиям.
 *
 * Парсит векторные drawable (ограниченное подмножество: M/L/C/Q/A/Z, заливка,
 * обводка, round/butt caps, group с rotation), рендерит в PNG и имитирует
 * ColorFilter.tint: RGB иконки заменяется цветом tint, альфа сохраняется.
 *
 * Запуск:  node scripts/preview-menu-icons.mjs [выходная папка]
 * Выход:   animals.png и classic.png — строки: выбранный таб, невыбранный таб,
 *          кнопка ИГРАТЬ, мелкий ряд 44px (реальный масштаб ×2).
 *
 * Зависимостей нет: PNG собирается вручную (zlib из стандартной библиотеки).
 */

import fs from "node:fs";
import path from "node:path";
import zlib from "node:zlib";

// ── Палитра приложения (res/values/colors.xml, animals переопределяет акцент) ──
const PAPER = [0xf6, 0xf1, 0xe5];
const INK = [0x17, 0x15, 0x12];
const INK_FAINT = [0x8f, 0x88, 0x7b];
const GREEN = [0x6d, 0xbe, 0x45]; // animals accent_yellow (кнопка ИГРАТЬ / выбранный таб)
const YELLOW = [0xff, 0xd2, 0x3f]; // classic accent_yellow

const ICONS = ["ic_menu_play", "ic_menu_statistics", "ic_menu_achievements", "ic_menu_settings"];

// ── Разбор XML ───────────────────────────────────────────────────────────────

export function attr(text, name) {
  const m = text.match(new RegExp(`android:${name}="([^"]*)"`));
  return m ? m[1] : null;
}

export function parseColor(value) {
  if (!value || value.startsWith("@")) return { rgb: [255, 255, 255], a: 0 }; // @android:color/transparent и др.
  const hex = value.replace("#", "");
  if (hex.length === 6) return { rgb: [0, 1, 2].map(i => parseInt(hex.slice(i * 2, i * 2 + 2), 16)), a: 1 };
  if (hex.length === 8) {
    return {
      rgb: [2, 3, 4].map(i => parseInt(hex.slice(i * 2, i * 2 + 2), 16)),
      a: parseInt(hex.slice(0, 2), 16) / 255,
    };
  }
  throw new Error("Непонятный цвет: " + value);
}

/** Элементы в порядке документа: path сам по себе или path внутри group (rotation). */
export function parseVector(file) {
  const xml = fs.readFileSync(file, "utf8").replace(/<!--[\s\S]*?-->/g, "");
  const items = [];
  const re = /<group\b[^>]*>[\s\S]*?<\/group>|<path\b[^>]*\/>/g;
  for (const match of xml.match(re)) {
    if (match.startsWith("<group")) {
      const inner = match.match(/<path\b[^>]*\/>/)[0];
      items.push({
        d: attr(inner, "pathData"),
        fill: attr(inner, "fillColor"),
        fillAlpha: parseFloat(attr(inner, "fillAlpha") || "1"),
        stroke: attr(inner, "strokeColor"),
        strokeAlpha: parseFloat(attr(inner, "strokeAlpha") || "1"),
        strokeWidth: parseFloat(attr(inner, "strokeWidth") || "0"),
        cap: attr(inner, "strokeLineCap") || "butt",
        rotation: parseFloat(attr(match, "rotation") || "0"),
        pivot: [parseFloat(attr(match, "pivotX") || "0"), parseFloat(attr(match, "pivotY") || "0")],
      });
    } else {
      items.push({
        d: attr(match, "pathData"),
        fill: attr(match, "fillColor"),
        fillAlpha: parseFloat(attr(match, "fillAlpha") || "1"),
        stroke: attr(match, "strokeColor"),
        strokeAlpha: parseFloat(attr(match, "strokeAlpha") || "1"),
        strokeWidth: parseFloat(attr(match, "strokeWidth") || "0"),
        cap: attr(match, "strokeLineCap") || "butt",
        rotation: 0,
        pivot: null,
      });
    }
  }
  return items;
}

// ── Геометрия ────────────────────────────────────────────────────────────────

export function numbers(text) {
  return text.match(/-?\d*\.?\d+(?:[eE][-+]?\d+)?/g)?.map(Number) ?? [];
}

/** Дуга → кубические безье (алгоритм из спецификации SVG, приложение B). */
export function arcToCubics(x1, y1, rx, ry, phiDeg, fa, fs, x2, y2) {
  if (rx === 0 || ry === 0) return [[x1, y1, x2, y2, x2, y2]];
  rx = Math.abs(rx); ry = Math.abs(ry);
  const phi = (phiDeg * Math.PI) / 180;
  const cosPhi = Math.cos(phi), sinPhi = Math.sin(phi);
  let dx = (x1 - x2) / 2, dy = (y1 - y2) / 2;
  let x1p = cosPhi * dx + sinPhi * dy;
  let y1p = -sinPhi * dx + cosPhi * dy;
  const lambda = (x1p * x1p) / (rx * rx) + (y1p * y1p) / (ry * ry);
  if (lambda > 1) {
    const s = Math.sqrt(lambda);
    rx *= s; ry *= s;
  }
  const sign = fa !== fs ? 1 : -1;
  const num = rx * rx * ry * ry - rx * rx * y1p * y1p - ry * ry * x1p * x1p;
  const den = rx * rx * y1p * y1p + ry * ry * x1p * x1p;
  const co = sign * Math.sqrt(Math.max(0, num / den));
  const cxp = (co * rx * y1p) / ry;
  const cyp = (-co * ry * x1p) / rx;
  const cx = cosPhi * cxp - sinPhi * cyp + (x1 + x2) / 2;
  const cy = sinPhi * cxp + cosPhi * cyp + (y1 + y2) / 2;
  const angle = (ux, uy, vx, vy) => {
    const dot = ux * vx + uy * vy;
    const len = Math.hypot(ux, uy) * Math.hypot(vx, vy);
    let a = Math.acos(Math.min(1, Math.max(-1, dot / (len || 1))));
    if (ux * vy - uy * vx < 0) a = -a;
    return a;
  };
  const theta1 = angle(1, 0, (x1p - cxp) / rx, (y1p - cyp) / ry);
  let dTheta = angle((x1p - cxp) / rx, (y1p - cyp) / ry, (-x1p - cxp) / rx, (-y1p - cyp) / ry);
  if (!fs && dTheta > 0) dTheta -= 2 * Math.PI;
  if (fs && dTheta < 0) dTheta += 2 * Math.PI;
  const segments = Math.ceil(Math.abs(dTheta) / (Math.PI / 2));
  const delta = dTheta / segments;
  const t = (4 / 3) * Math.tan(delta / 4);
  const out = [];
  let th = theta1;
  for (let i = 0; i < segments; i++) {
    const th2 = th + delta;
    const pt = (a) => [cx + rx * Math.cos(a), cy + ry * Math.sin(a)];
    const [xa, ya] = pt(th);
    const [xb, yb] = pt(th2);
    // Производные дуги
    const d1x = -rx * Math.sin(th), d1y = ry * Math.cos(th);
    const d2x = -rx * Math.sin(th2), d2y = ry * Math.cos(th2);
    const c1 = [xa + t * d1x, ya + t * d1y];
    const c2 = [xb - t * d2x, yb - t * d2y];
    out.push([c1[0], c1[1], c2[0], c2[1], xb, yb]);
    th = th2;
  }
  return out;
}

/** pathData → массив подконтуров (массивы точек [x,y]). M/L/C/Q/A/Z + относительные. */
export function flatten(d, steps = 24) {
  const tokens = d.match(/[MLCQAZmlcqaz]|[-+]?(?:\d*\.\d+|\d+)(?:[eE][-+]?\d+)?/g) ?? [];
  const subs = [];
  let cur = null;
  let cx = 0, cy = 0, sx = 0, sy = 0;
  let lastCmd = "M";
  let i = 0;
  const next = () => parseFloat(tokens[i++]);
  while (i < tokens.length) {
    let cmd = tokens[i];
    if (/[A-Za-z]/.test(cmd)) {
      i++;
    } else {
      // Неявный повтор: после M/m пары координат читаются как L/l
      cmd = lastCmd === "M" ? "L" : lastCmd === "m" ? "l" : lastCmd;
    }
    lastCmd = cmd;
    const rel = cmd >= "a"; // строчная буква = относительные координаты
    const c = cmd.toUpperCase();
    if (c === "M" || c === "L") {
      let x = next(), y = next();
      if (rel) { x += cx; y += cy; }
      if (c === "M") { cur = []; subs.push(cur); sx = x; sy = y; }
      cx = x; cy = y;
      cur.push([x, y]);
    } else if (c === "C") {
      let x1 = next(), y1 = next(), x2 = next(), y2 = next();
      let x = next(), y = next();
      if (rel) { x1 += cx; y1 += cy; x2 += cx; y2 += cy; x += cx; y += cy; }
      for (let s = 1; s <= steps; s++) {
        const t = s / steps, mt = 1 - t;
        const a = mt * mt * mt, b = 3 * mt * mt * t, cc = 3 * mt * t * t, dd = t * t * t;
        cur.push([a * cx + b * x1 + cc * x2 + dd * x, a * cy + b * y1 + cc * y2 + dd * y]);
      }
      cx = x; cy = y;
    } else if (c === "Q") {
      let x1 = next(), y1 = next();
      let x = next(), y = next();
      if (rel) { x1 += cx; y1 += cy; x += cx; y += cy; }
      for (let s = 1; s <= steps; s++) {
        const t = s / steps, mt = 1 - t;
        cur.push([mt * mt * cx + 2 * mt * t * x1 + t * t * x, mt * mt * cy + 2 * mt * t * y1 + t * t * y]);
      }
      cx = x; cy = y;
    } else if (c === "A") {
      const rx = next(), ry = next(), phi = next();
      const fa = next(), fs = next();
      let x = next(), y = next();
      if (rel) { x += cx; y += cy; }
      for (const bez of arcToCubics(cx, cy, rx, ry, phi, fa, fs, x, y)) {
        const [q1x, q1y, q2x, q2y, ex, ey] = bez;
        for (let s = 1; s <= steps; s++) {
          const t = s / steps, mt = 1 - t;
          const a = mt * mt * mt, b = 3 * mt * mt * t, cc = 3 * mt * t * t, dd = t * t * t;
          cur.push([a * cx + b * q1x + cc * q2x + dd * ex, a * cy + b * q1y + cc * q2y + dd * ey]);
        }
        cx = ex; cy = ey;
      }
    } else if (c === "Z") {
      if (cur && cur.length) cur.push([sx, sy]);
      cx = sx; cy = sy;
      cur = null;
    }
  }
  return subs.filter(s => s.length > 1);
}

export function rotatePoint(p, pivot, deg) {
  if (!pivot || deg === 0) return p;
  const rad = (deg * Math.PI) / 180;
  const cos = Math.cos(rad), sin = Math.sin(rad);
  const dx = p[0] - pivot[0], dy = p[1] - pivot[1];
  return [pivot[0] + dx * cos - dy * sin, pivot[1] + dx * sin + dy * cos];
}

// ── Растеризация ─────────────────────────────────────────────────────────────

/** Альфа-буфер иконки: элементы смешиваются «поверх» (порядок документа). */
export function renderIconAlpha(items, viewport, size) {
  const buf = new Float32Array(size * size);
  const scale = size / viewport;
  for (const item of items) {
    // Альфы заливки и обводки считаются раздельно: путь может иметь
    // прозрачную заливку (@android:color/transparent) при видимой обводке.
    const fillA = item.fill ? parseColor(item.fill).a * (item.fillAlpha ?? 1) : 0;
    const strokeA = item.stroke ? parseColor(item.stroke).a * (item.strokeAlpha ?? 1) : 0;
    if (fillA === 0 && strokeA === 0) continue;
    const subs = flatten(item.d).map(sub => sub.map(p => rotatePoint(p, item.pivot, item.rotation)));
    const alpha = new Float32Array(size * size); // слой текущего элемента

    if (item.fill && fillA > 0) {
      // Чётно-нечётная заливка по сканлайнам
      const yy = new Float32Array(size);
      for (let py = 0; py < size; py++) yy[py] = (py + 0.5) / scale;
      for (let py = 0; py < size; py++) {
        const yc = yy[py];
        const xs = [];
        for (const sub of subs) {
          for (let k = 0; k < sub.length; k++) {
            const [x1, y1] = sub[k];
            const [x2, y2] = sub[(k + 1) % sub.length];
            if ((y1 <= yc && y2 > yc) || (y2 <= yc && y1 > yc)) {
              xs.push(x1 + ((yc - y1) * (x2 - x1)) / (y2 - y1));
            }
          }
        }
        xs.sort((p, q) => p - q);
        for (let j = 0; j + 1 < xs.length; j += 2) {
          const from = Math.max(0, Math.ceil(xs[j] * scale - 0.5));
          const to = Math.min(size - 1, Math.floor(xs[j + 1] * scale - 0.5));
          for (let px = from; px <= to; px++) alpha[py * size + px] = fillA;
        }
      }
    }

    if (item.stroke && item.strokeWidth > 0 && strokeA > 0) {
      const r = (item.strokeWidth / 2) * scale;
      const round = item.cap === "round";
      for (const sub of subs) {
        const n = sub.length;
        const isClosed = Math.hypot(sub[0][0] - sub[n - 1][0], sub[0][1] - sub[n - 1][1]) * scale < 0.75;
        const segs = [];
        for (let k = 0; k < n - 1; k++) segs.push([sub[k], sub[k + 1]]);
        if (isClosed) segs.push([sub[n - 1], sub[0]]);
        for (const [[x1v, y1v], [x2v, y2v]] of segs) {
          const x1 = x1v * scale, y1 = y1v * scale, x2 = x2v * scale, y2 = y2v * scale;
          const minX = Math.floor(Math.min(x1, x2) - r - 1), maxX = Math.ceil(Math.max(x1, x2) + r + 1);
          const minY = Math.floor(Math.min(y1, y2) - r - 1), maxY = Math.ceil(Math.max(y1, y2) + r + 1);
          const dx = x2 - x1, dy = y2 - y1;
          const len2 = dx * dx + dy * dy || 1;
          for (let py = Math.max(0, minY); py <= Math.min(size - 1, maxY); py++) {
            for (let px = Math.max(0, minX); px <= Math.min(size - 1, maxX); px++) {
              const xc = px + 0.5, yc = py + 0.5;
              let t = ((xc - x1) * dx + (yc - y1) * dy) / len2;
              t = Math.max(0, Math.min(1, t));
              const qx = x1 + t * dx, qy = y1 + t * dy;
              let inside = (xc - qx) * (xc - qx) + (yc - qy) * (yc - qy) <= r * r;
              if (!inside && round) {
                const d1 = Math.hypot(xc - x1, yc - y1);
                const d2 = Math.hypot(xc - x2, yc - y2);
                inside = d1 <= r || d2 <= r;
              }
              if (inside && alpha[py * size + px] < strokeA) alpha[py * size + px] = strokeA;
            }
          }
        }
      }
    }

    // Слой элемента поверх накопленного (тот же RGB → важно только «поверх»)
    for (let k = 0; k < buf.length; k++) {
      const b = buf[k], s = alpha[k];
      buf[k] = s + b * (1 - s);
    }
  }
  return buf;
}

// ── PNG (RGBA) ───────────────────────────────────────────────────────────────

const CRC_TABLE = (() => {
  const t = new Uint32Array(256);
  for (let n = 0; n < 256; n++) {
    let c = n;
    for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
    t[n] = c >>> 0;
  }
  return t;
})();

function crc32(buf) {
  let c = 0xffffffff;
  for (const byte of buf) c = CRC_TABLE[(c ^ byte) & 0xff] ^ (c >>> 8);
  return (c ^ 0xffffffff) >>> 0;
}

function chunk(type, data) {
  const len = Buffer.alloc(4);
  len.writeUInt32BE(data.length);
  const body = Buffer.concat([Buffer.from(type, "ascii"), data]);
  const crc = Buffer.alloc(4);
  crc.writeUInt32BE(crc32(body));
  return Buffer.concat([len, body, crc]);
}

export function writePng(file, width, height, rgba) {
  const ihdr = Buffer.alloc(13);
  ihdr.writeUInt32BE(width, 0);
  ihdr.writeUInt32BE(height, 4);
  ihdr[8] = 8; // бит на канал
  ihdr[9] = 6; // RGBA
  const raw = Buffer.alloc(height * (width * 4 + 1));
  for (let y = 0; y < height; y++) {
    raw[y * (width * 4 + 1)] = 0; // фильтр None
    rgba.copy(raw, y * (width * 4 + 1) + 1, y * width * 4, (y + 1) * width * 4);
  }
  const png = Buffer.concat([
    Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]),
    chunk("IHDR", ihdr),
    chunk("IDAT", zlib.deflateSync(raw, { level: 9 })),
    chunk("IEND", Buffer.alloc(0)),
  ]);
  fs.writeFileSync(file, png);
}

// ── Сборка листа ─────────────────────────────────────────────────────────────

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

const SS = 4;          // суперсэмплинг
const ICON_SS = 88 * SS; // рендер иконки 88px с ×4
const CELL = 96;
const SMALL = 44;

function pasteIcon(scene, sceneSize, iconAlpha, iconSize, tint, ox, oy) {
  for (let y = 0; y < iconSize; y++) {
    for (let x = 0; x < iconSize; x++) {
      const a = iconAlpha[y * iconSize + x];
      if (a <= 0.001) continue;
      const k = (oy + y) * sceneSize + ox + x;
      scene[k * 4 + 0] = Math.round(tint[0] * a + scene[k * 4 + 0] * (1 - a));
      scene[k * 4 + 1] = Math.round(tint[1] * a + scene[k * 4 + 1] * (1 - a));
      scene[k * 4 + 2] = Math.round(tint[2] * a + scene[k * 4 + 2] * (1 - a));
      scene[k * 4 + 3] = 255;
    }
  }
}

function pasteColor(scene, sceneSize, mask, color) {
  for (let k = 0; k < sceneSize * sceneSize; k++) {
    const a = mask[k];
    if (a <= 0.001) continue;
    scene[k * 4 + 0] = Math.round(color[0] * a + scene[k * 4 + 0] * (1 - a));
    scene[k * 4 + 1] = Math.round(color[1] * a + scene[k * 4 + 1] * (1 - a));
    scene[k * 4 + 2] = Math.round(color[2] * a + scene[k * 4 + 2] * (1 - a));
    scene[k * 4 + 3] = 255;
  }
}

function buildSheet(flavorDir, accent, outFile) {
  const parsed = ICONS.map(name => parseVector(path.join(flavorDir, `${name}.xml`)));
  const rendered = parsed.map(items => renderIconAlpha(items, 24, ICON_SS));
  const big = rendered.map(buf => downsample(buf, ICON_SS, SS));        // 88px
  const small = big.map(({ buf, size }) => downsample(buf, size, 2));   // 44px

  const cols = 4;
  const size = 16 + cols * CELL + 16;
  const rows = [CELL, CELL, CELL, SMALL + 12];
  const height = 16 + rows.reduce((s, r) => s + r + 12, 0) + 4;

  const scene = Buffer.alloc(size * height * 4);
  for (let k = 0; k < size * height; k++) {
    scene[k * 4] = PAPER[0]; scene[k * 4 + 1] = PAPER[1]; scene[k * 4 + 2] = PAPER[2]; scene[k * 4 + 3] = 255;
  }

  let y = 16;
  // Выбранный таб: акцентная плашка + Ink
  const chip = roundedRectAlpha(size, 16 + 4, y + 4, 88, 88, 16);
  pasteColor(scene, size, chip, accent);
  big.forEach(({ buf, size: s }, i) => pasteIcon(scene, size, buf, s, INK, 16 + i * CELL + (CELL - s) / 2, y + (CELL - s) / 2));
  y += rows[0] + 12;

  // Невыбранный таб: бумага + InkFaint
  big.forEach(({ buf, size: s }, i) => pasteIcon(scene, size, buf, s, INK_FAINT, 16 + i * CELL + (CELL - s) / 2, y + (CELL - s) / 2));
  y += rows[1] + 12;

  // Кнопка ИГРАТЬ: акцентная плашка + Ink
  const btn = roundedRectAlpha(size, 16, y, cols * CELL, 96, 14);
  pasteColor(scene, size, btn, accent);
  big.forEach(({ buf, size: s }, i) => pasteIcon(scene, size, buf, s, INK, 16 + i * CELL + (CELL - s) / 2, y + 4));
  y += rows[2] + 12;

  // Мелкий ряд: невыбранный таб в ×2 плотности
  small.forEach(({ buf, size: s }, i) => pasteIcon(scene, size, buf, s, INK_FAINT, 16 + i * CELL + (CELL - s) / 2, y));
  y += rows[3];

  writePng(outFile, size, height, scene);
  console.log("OK", outFile, `${size}x${height}`);
}

function main() {
  const outDir = process.argv[2] ?? "build/icon-preview";
  fs.mkdirSync(outDir, { recursive: true });
  buildSheet("app/src/animals/res/drawable", GREEN, path.join(outDir, "animals.png"));
  buildSheet("app/src/main/res/drawable", YELLOW, path.join(outDir, "classic.png"));
}

// Запускаем сборку только при прямом вызове, не при импорте функций
import { pathToFileURL } from "node:url";
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  main();
}
