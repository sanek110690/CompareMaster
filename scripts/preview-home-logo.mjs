#!/usr/bin/env node
/**
 * Превью логотипов главного экрана (logo_home + logo_home_accent).
 *
 * Рендерит векторные слои из app/src/<edition>/res/drawable/ на бумажном
 * фоне издания - так логотип выглядит в приложении (HomeScreen). Анимация
 * живёт в Compose, здесь она симулируется двумя фазами акцента:
 * покой (x1.0) и «искра» (x1.22 от центра 108-сетки).
 *
 * Запуск: node scripts/preview-home-logo.mjs
 */

import fs from "node:fs";
import { flatten, writePng } from "./preview-menu-icons.mjs";

// Бумага изданий (как AppColors.Paper).
const PAPERS = {
  classic: [0xf6, 0xf1, 0xe5],
  animals: [0xf6, 0xf1, 0xe5],
  famous: [0xf8, 0xef, 0xdc],
};

// Парсит <path .../> из vector-файла в элементы {d, fill, stroke, color}.
function parseVector(file) {
  const xml = fs.readFileSync(file, "utf8");
  const items = [];
  for (const m of xml.matchAll(/<path\b([^>]*)\/>/g)) {
    const attrs = m[1];
    const attr = (name) => attrs.match(new RegExp(`android:${name}="([^"]*)"`))?.[1];
    const fillColor = attr("fillColor");
    const strokeColor = attr("strokeColor");
    items.push({
      d: attr("pathData"),
      fill: Boolean(fillColor),
      stroke: strokeColor ? parseFloat(attr("strokeWidth")) : 0,
      color: hexToRgba(fillColor ?? strokeColor),
    });
  }
  return items;
}

// #RRGGBB или #AARRGGBB → [r,g,b] или [r,g,b,a].
function hexToRgba(hex) {
  if (hex.length === 7) return [parseInt(hex.slice(1, 3), 16), parseInt(hex.slice(3, 5), 16), parseInt(hex.slice(5, 7), 16)];
  return [
    parseInt(hex.slice(3, 5), 16),
    parseInt(hex.slice(5, 7), 16),
    parseInt(hex.slice(7, 9), 16),
    parseInt(hex.slice(1, 3), 16) / 255,
  ];
}

const VP = 108;
const MASTER = VP * 4;

// Альфа-слой элемента (сканлайны для заливки, капсулы для обводки) —
// та же логика, что в render-launcher-icons.mjs.
function layerAlpha(item, size) {
  const buf = new Float32Array(size * size);
  const scale = size / VP;
  const subs = flatten(item.d);

  if (item.fill) {
    for (let py = 0; py < size; py++) {
      const yc = (py + 0.5) / scale;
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
        for (let px = from; px <= to; px++) buf[py * size + px] = 1;
      }
    }
  }

  if (item.stroke) {
    const r = (item.stroke / 2) * scale;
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
            const inside = (xc - qx) ** 2 + (yc - qy) ** 2 <= r * r ||
              Math.hypot(xc - x1, yc - y1) <= r || Math.hypot(xc - x2, yc - y2) <= r;
            if (inside) buf[py * size + px] = 1;
          }
        }
      }
    }
  }
  return buf;
}

/** Площадной даунсэмплинг MASTER → size с маской центра (круг r=size/2). */
function downsampleTo(buf, size, circleMask) {
  const S = MASTER;
  const out = new Float32Array(size * size);
  for (let y = 0; y < size; y++) {
    const y0 = (y * S) / size, y1 = ((y + 1) * S) / size;
    const iy0 = Math.floor(y0), iy1 = Math.min(S, Math.ceil(y1));
    for (let x = 0; x < size; x++) {
      const x0 = (x * S) / size, x1 = ((x + 1) * S) / size;
      const ix0 = Math.floor(x0), ix1 = Math.min(S, Math.ceil(x1));
      let sum = 0, wsum = 0;
      for (let sy = iy0; sy < iy1; sy++) {
        const wy = Math.min(y1, sy + 1) - Math.max(y0, sy);
        if (wy <= 0) continue;
        for (let sx = ix0; sx < ix1; sx++) {
          const wx = Math.min(x1, sx + 1) - Math.max(x0, sx);
          if (wx <= 0) continue;
          sum += buf[sy * S + sx] * wx * wy;
          wsum += wx * wy;
        }
      }
      let v = wsum > 0 ? sum / wsum : 0;
      if (circleMask) {
        const dx = x + 0.5 - size / 2, dy = y + 0.5 - size / 2;
        const edge = size / 2 - 1;
        v *= Math.max(0, Math.min(1, edge - Math.hypot(dx, dy)));
      }
      out[y * size + x] = v;
    }
  }
  return out;
}

/** Акцент, отмасштабированный вокруг своей точки (как Compose TransformOrigin). */
function scaleAroundCenter(alpha, size, k, ox, oy) {
  const out = new Float32Array(size * size);
  const cx = ox * size, cy = oy * size;
  for (let y = 0; y < size; y++) {
    for (let x = 0; x < size; x++) {
      const sx = cx + (x + 0.5 - cx) / k - 0.5;
      const sy = cy + (y + 0.5 - cy) / k - 0.5;
      const x0 = Math.max(0, Math.floor(sx)), x1 = Math.min(size - 1, x0 + 1);
      const y0 = Math.max(0, Math.floor(sy)), y1 = Math.min(size - 1, y0 + 1);
      const fx = sx - x0, fy = sy - y0;
      const v =
        alpha[y0 * size + x0] * (1 - fx) * (1 - fy) +
        alpha[y0 * size + x1] * fx * (1 - fy) +
        alpha[y1 * size + x0] * (1 - fx) * fy +
        alpha[y1 * size + x1] * fx * fy;
      out[y * size + x] = v;
    }
  }
  return out;
}

// Точки масштабирования акцента — те же float-ресурсы logo_accent_origin_*
// (values/dimens.xml flavor'а), центр детали в долях 108-сетки.
const ORIGINS = {
  classic: [0.5185, 0.75],
  animals: [0.4935, 0.701],
  famous: [0.5185, 0.74537],
};

const SIZE = 240;

function renderLogo(edition, twinkleK) {
  const rgba = Buffer.alloc(SIZE * SIZE * 4);
  const alpha = new Float32Array(SIZE * SIZE);
  const paper = PAPERS[edition];
  for (let k = 0; k < SIZE * SIZE; k++) {
    rgba[k * 4] = paper[0];
    rgba[k * 4 + 1] = paper[1];
    rgba[k * 4 + 2] = paper[2];
    rgba[k * 4 + 3] = 255;
  }

  const paint = (buf, color) => {
    const ca = color.length > 3 ? color[3] : 1;
    for (let k = 0; k < SIZE * SIZE; k++) {
      const a = buf[k] * ca;
      if (a <= 0.001) continue;
      const dA = alpha[k];
      const outA = a + dA * (1 - a);
      if (outA <= 0.001) continue;
      rgba[k * 4] = Math.round((color[0] * a + rgba[k * 4] * dA * (1 - a)) / outA);
      rgba[k * 4 + 1] = Math.round((color[1] * a + rgba[k * 4 + 1] * dA * (1 - a)) / outA);
      rgba[k * 4 + 2] = Math.round((color[2] * a + rgba[k * 4 + 2] * dA * (1 - a)) / outA);
      alpha[k] = outA;
      rgba[k * 4 + 3] = Math.round(outA * 255);
    }
  };

  for (const item of parseVector(`app/src/${edition}/res/drawable/logo_home.xml`)) {
    paint(downsampleTo(layerAlpha(item, MASTER), SIZE, false), item.color);
  }
  const accent = parseVector(`app/src/${edition}/res/drawable/logo_home_accent.xml`);
  const [ox, oy] = ORIGINS[edition];
  for (const item of accent) {
    const buf = downsampleTo(layerAlpha(item, MASTER), SIZE, false);
    paint(scaleAroundCenter(buf, SIZE, twinkleK, ox, oy), item.color);
  }
  return rgba;
}

// Лента: издания в столбик, фазы акцента в ряд (покой → искра).
const PHASES = [1.0, 1.22];
const pad = 10;
const W = pad * (PHASES.length + 1) + SIZE * PHASES.length;
const H = pad * 4 + SIZE * 3;
const scene = Buffer.alloc(W * H * 4);
for (let k = 0; k < W * H; k++) {
  scene[k * 4] = 0xff; scene[k * 4 + 1] = 0xff; scene[k * 4 + 2] = 0xff; scene[k * 4 + 3] = 255;
}
["classic", "animals", "famous"].forEach((edition, row) => {
  PHASES.forEach((k, col) => {
    const img = renderLogo(edition, k);
    const ox = pad + col * (SIZE + pad);
    const oy = pad + row * (SIZE + pad);
    for (let y = 0; y < SIZE; y++) {
      for (let x = 0; x < SIZE; x++) {
        const s = (y * SIZE + x) * 4;
        const d = ((oy + y) * W + ox + x) * 4;
        const a = img[s + 3] / 255;
        scene[d] = Math.round(img[s] * a + scene[d] * (1 - a));
        scene[d + 1] = Math.round(img[s + 1] * a + scene[d + 1] * (1 - a));
        scene[d + 2] = Math.round(img[s + 2] * a + scene[d + 2] * (1 - a));
      }
    }
  });
});
fs.mkdirSync("build/home-logo", { recursive: true });
writePng("build/home-logo/preview.png", W, H, scene);
console.log("OK build/home-logo/preview.png");
