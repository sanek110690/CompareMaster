#!/usr/bin/env node
/**
 * journey_background.png для movies: тёмный «кинозал» (640×960).
 * Градиент сверху-вниз + мягкий золотой луч проектора из правого верхнего
 * угла. Без зависимостей: PNG собирается вручную (zlib из node:zlib).
 * Запуск: node scripts/movies/make-journey-bg.mjs
 */
import fs from "node:fs";
import path from "node:path";
import zlib from "node:zlib";

const W = 640, H = 960;

// Цвета (синхронно с app/src/movies/res/values/colors.xml)
const TOP = [0x24, 0x1f, 0x31];    // светлее вверху (экран светит)
const BOTTOM = [0x12, 0x0f, 0x18]; // темнее к низу (зал)
const GOLD = [0xe6, 0xb4, 0x2c];

// Линейный вертикальный градиент + аддитивный луч из (W*0.85, -50)
const px = Buffer.alloc(W * H * 4);
for (let y = 0; y < H; y++) {
  const t = y / (H - 1);
  const base = [
    Math.round(TOP[0] + (BOTTOM[0] - TOP[0]) * t),
    Math.round(TOP[1] + (BOTTOM[1] - TOP[1]) * t),
    Math.round(TOP[2] + (BOTTOM[2] - TOP[2]) * t),
  ];
  for (let x = 0; x < W; x++) {
    // Луч: расстояние до прямой из (W*0.85,0) с наклоном
    const dx = x - W * 0.85;
    const dy = y;
    // Нормированное расстояние до оси луча (идёт влево-вниз)
    const axisX = W * 0.85 - y * 0.25;
    const dist = Math.abs(x - axisX) / Math.max(60, y * 0.35);
    const glow = Math.max(0, 1 - dist) ** 2 * 0.16 * (1 - t * 0.75);
    const k = (y * W + x) * 4;
    px[k] = Math.min(255, Math.round(base[0] + GOLD[0] * glow));
    px[k + 1] = Math.min(255, Math.round(base[1] + GOLD[1] * glow));
    px[k + 2] = Math.min(255, Math.round(base[2] + GOLD[2] * glow));
    px[k + 3] = 255;
  }
}

// ..png encode (как в скриптах-превью)
function crc32(buf) {
  let table = crc32.table;
  if (!table) {
    table = crc32.table = new Int32Array(256);
    for (let n = 0; n < 256; n++) {
      let c = n;
      for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
      table[n] = c;
    }
  }
  let c = -1;
  for (let i = 0; i < buf.length; i++) c = table[(c ^ buf[i]) & 0xff] ^ (c >>> 8);
  return (c ^ -1) >>> 0;
}

function chunk(type, data) {
  const len = Buffer.alloc(4);
  len.writeUInt32BE(data.length);
  const typeData = Buffer.concat([Buffer.from(type, "ascii"), data]);
  const crc = Buffer.alloc(4);
  crc.writeUInt32BE(crc32(typeData));
  return Buffer.concat([len, typeData, crc]);
}

const ihdr = Buffer.alloc(13);
ihdr.writeUInt32BE(W, 0);
ihdr.writeUInt32BE(H, 4);
ihdr[8] = 8; ihdr[9] = 6; ihdr[10] = 0; ihdr[11] = 0; ihdr[12] = 0;

// Raw: фильтр 0 на каждую строку
const raw = Buffer.alloc((W * 4 + 1) * H);
for (let y = 0; y < H; y++) {
  raw[y * (W * 4 + 1)] = 0;
  px.copy(raw, y * (W * 4 + 1) + 1, y * W * 4, (y + 1) * W * 4);
}
const idat = zlib.deflateSync(raw, { level: 9 });
const png = Buffer.concat([
  Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]),
  chunk("IHDR", ihdr),
  chunk("IDAT", idat),
  chunk("IEND", Buffer.alloc(0)),
]);

const out = path.resolve("app/src/movies/res/drawable/journey_background.png");
fs.mkdirSync(path.dirname(out), { recursive: true });
fs.writeFileSync(out, png);
console.log("OK", out, `${W}x${H}`, png.length, "bytes");
