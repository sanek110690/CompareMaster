#!/usr/bin/env node
/**
 * Лаунчер-иконки изданий: legacy-миpng (API 24-25) + превью.
 *
 * Растеризует те же слои, что ic_launcher_foreground_<edition>.xml
 * (координаты дублируются - менять синхронно). Выход:
 *   - app/src/<edition>/res/mipmap-<dpi>/ic_launcher.png и
 *     ic_launcher_round.png (48/72/96/144/192 - mdpi..xxxhdpi);
 *   - build/launcher-icon-<edition>/preview.png - квадратная и круглая
 *     256px рядом на бумажном фоне (визуальная проверка);
 *   - build/launcher-icon-<edition>/store-512.png и store-512-round.png -
 *     512×512 для витрин (Google Play / RuStore: нужен полнокадровый
 *     квадрат; круглая - запасной вариант под маску).
 *
 * Запуск: node scripts/render-launcher-icons.mjs [edition ...]
 *         (без аргументов - все издания)
 *
 * Зависимостей нет: геометрия - flatten() из preview-menu-icons.mjs,
 * PNG собирается вручную (zlib из стандартной библиотеки).
 */

import fs from "node:fs";
import path from "node:path";
import { flatten, writePng } from "./preview-menu-icons.mjs";

// ── Палитра изданий ──
const YELLOW = [0xff, 0xd2, 0x3f]; // classic: accent_yellow / фон
const GREEN = [0x6d, 0xbe, 0x45];  // animals: accent_yellow / фон
const INK = [0x17, 0x15, 0x12];    // ink / контур и тень classic
const PAPER = [0xf6, 0xf1, 0xe5];  // paper / заливка трубки classic
const PINK = [0xff, 0x6b, 0x9d];   // classic: accent_pink / сердцевина точки
const WHITE = [0xff, 0xff, 0xff];  // animals: арт
const WHITE_CC = [0xff, 0xff, 0xff, 0.8]; // animals: боковые бобны (80%)
// Палитра famous («Красная дорожка»): менять синхронно с colors.xml издания.
const GOLD = [0xf2, 0xb9, 0x0d];       // famous: accent_yellow / фон
const INK_F = [0x1d, 0x17, 0x12];      // famous: ink / контур и тень
const CHAMPAGNE = [0xf8, 0xef, 0xdc];  // famous: paper / заливка трубки
// Палитра inventions («Industrial»): менять синхронно с colors.xml издания.
const INK_I = [0x1a, 0x1a, 0x1a];              // ink / фон и контуры
const COPPER = [0xff, 0x8f, 0x00];             // accent_yellow / медь
const BRASS_CC = [0xff, 0xc1, 0x07, 0.4];      // блик трубки (40%)
const INK_I_SOFT = [0x1a, 0x1a, 0x1a, 0.25];   // тень артворка
const GRID_A = [0x2a, 0x2a, 0x2a];             // сетка фон: главные оси
const GRID_B = [0x22, 0x22, 0x22];             // сетка фон: четверти
const CARMINE = [0xef, 0x47, 0x6f];    // famous: accent_pink / сердцевина звезды
// Палитра movies («Кинозал», тёмная): менять синхронно с colors.xml издания.
// Акценты здесь — светлые「прямые» цвета палитры: прожекторное золото.
const INK_M = [0x17, 0x14, 0x1f];      // ink Movies: на деле чернильный (тёмный) контур
const CREAM = [0xf2, 0xec, 0xdd];      // movies ink: крем «экранного» света
const GOLD_M = [0xe6, 0xb4, 0x2c];     // movies accent_yellow: золото прожектора
const HALL = [0x17, 0x14, 0x1f];       // movies paper: фон кинозала
const HALL_2 = [0x24, 0x1f, 0x31];     // movies card: плиты фона
const GOLD_DIM = [0xe6, 0xb4, 0x2c, 0.12]; // луч (12%)
const GOLD_DIM2 = [0xe6, 0xb4, 0x2c, 0.08]; // луч (8%)

const VP = 108;   // viewport векторных слоёв
const MASTER = VP * 4; // суперсэмплинг ×4 → мастер-буфер 432px

// Слои в порядке документа (как в ic_launcher_foreground_<edition>.xml).
// Цвет - [r,g,b] или [r,g,b,a]; слой может иметь заливку, обводку или обе.
const EDITIONS = {
  classic: {
    resDir: "app/src/classic/res",
    bg: YELLOW,
    layers: [
      { d: "M40,51.5 C40,38.5 47.5,31.5 57,31.5 C67.5,31.5 75,38.5 75,48 C75,55 70.5,58 64.5,62 C60.5,64.7 59.5,66.5 59.5,69.5", stroke: 15, color: INK },
      { d: "M59.5,84.5 m-6.5,0 a6.5,6.5 0 1,0 13,0 a6.5,6.5 0 1,0 -13,0", fill: true, color: INK },
      { d: "M36.5,48 C36.5,35 44,28 53.5,28 C64,28 71.5,35 71.5,44.5 C71.5,51.5 67,54.5 61,58.5 C57,61.2 56,63 56,66", stroke: 15, color: INK },
      { d: "M56,81 m-6.5,0 a6.5,6.5 0 1,0 13,0 a6.5,6.5 0 1,0 -13,0", fill: true, color: INK },
      { d: "M36.5,48 C36.5,35 44,28 53.5,28 C64,28 71.5,35 71.5,44.5 C71.5,51.5 67,54.5 61,58.5 C57,61.2 56,63 56,66", stroke: 8.5, color: PAPER },
      { d: "M56,81 m-4,0 a4,4 0 1,0 8,0 a4,4 0 1,0 -8,0", fill: true, color: PINK },
    ],
  },
  animals: {
    resDir: "app/src/animals/res",
    bg: GREEN,
    layers: [
      { d: "M39.3,42.2 C39.3,33.7 45.8,29.2 53.8,29.2 C62.8,29.2 68.8,34.2 68.8,41.2 C68.8,46.7 65.3,49.2 60.3,52.7 C57.3,54.9 56.3,56.2 56.3,57.2", stroke: 13, color: WHITE },
      { d: "M53.3,83.9 C47.5,83.9 42.7,79.7 42.7,74.5 C42.7,70.3 45.5,67.5 48.7,67.5 C50.9,67.5 51.7,68.7 53.3,70.1 C54.1,68.7 55.7,67.5 57.9,67.5 C61.1,67.5 63.9,70.3 63.9,74.5 C63.9,79.7 59.1,83.9 53.3,83.9 Z", fill: true, stroke: 2.8, color: WHITE },
      { d: "M36.7,67.5 m-3.1,0 a3.1,3.1 0 1,0 6.2,0 a3.1,3.1 0 1,0 -6.2,0", fill: true, color: WHITE_CC },
      { d: "M69.9,67.5 m-3.1,0 a3.1,3.1 0 1,0 6.2,0 a3.1,3.1 0 1,0 -6.2,0", fill: true, color: WHITE_CC },
    ],
  },
  // Трубка - геометрия classic; точка знака - четырёхлучевая звезда
  // (герой celebration-анимации). См. ic_launcher_foreground_famous.xml.
  famous: {
    resDir: "app/src/famous/res",
    bg: GOLD,
    layers: [
      { d: "M40,51.5 C40,38.5 47.5,31.5 57,31.5 C67.5,31.5 75,38.5 75,48 C75,55 70.5,58 64.5,62 C60.5,64.7 59.5,66.5 59.5,69.5", stroke: 15, color: INK_F },
      { d: "M59.5,76 L61.5,82 L67.5,84 L61.5,86 L59.5,92 L57.5,86 L51.5,84 L57.5,82 Z", fill: true, color: INK_F },
      { d: "M36.5,48 C36.5,35 44,28 53.5,28 C64,28 71.5,35 71.5,44.5 C71.5,51.5 67,54.5 61,58.5 C57,61.2 56,63 56,66", stroke: 15, color: INK_F },
      { d: "M56,72.5 L58,78.5 L64,80.5 L58,82.5 L56,88.5 L54,82.5 L48,80.5 L54,78.5 Z", fill: true, color: INK_F },
      { d: "M36.5,48 C36.5,35 44,28 53.5,28 C64,28 71.5,35 71.5,44.5 C71.5,51.5 67,54.5 61,58.5 C57,61.2 56,63 56,66", stroke: 8.5, color: CHAMPAGNE },
      { d: "M56,74.9 L57.4,79.1 L61.6,80.5 L57.4,81.9 L56,86.1 L54.6,81.9 L50.4,80.5 L54.6,79.1 Z", fill: true, color: CARMINE },
    ],
  },
  // Индустриальный знак вопроса 1:1 с ic_launcher_foreground_inventions.xml:
  // труба с чернильным контуром и медной заливкой, латунный блик,
  // точка-гайка с отверстием и шлиц-крестом, чернильная тень (+3,+3).
  // Фон - антрацит с чертёжной сеткой (как в ic_launcher_background_inventions).
  inventions: {
    resDir: "app/src/inventions/res",
    bg: INK_I,
    layers: [
      // Чертёжная сетка фона (два приоритета линий).
      { d: "M0,54 L108,54 M54,0 L54,108", stroke: 0.5, color: GRID_A },
      { d: "M0,27 L108,27 M0,81 L108,81 M27,0 L27,108 M81,0 L81,108", stroke: 0.3, color: GRID_B },
      // Тень: чёрная 25%, смещение +3,+3 (геометрия со сдвигом - групп нет).
      { d: "M39,51 C39,37 46.5,30 56,30 C66.5,30 74,37 74,46.5 C74,53.5 69.5,56.5 63.5,60.5 C59.5,63.2 58.5,65 58.5,68", stroke: 16, color: [0, 0, 0, 0.25] },
      { d: "M58.5,81 m-5,0 a5,5 0 1,0 10,0 a5,5 0 1,0 -10,0", fill: true, color: [0, 0, 0, 0.25] },
      // Внешний чернильный контур трубки.
      { d: "M36,48 C36,34 43.5,27 53,27 C63.5,27 71,34 71,43.5 C71,50.5 66.5,53.5 60.5,57.5 C56.5,60.2 55.5,62 55.5,65", stroke: 16, color: INK_I },
      // Гайка: чернильная обводка (под заливкой, как в векторе).
      { d: "M55.5,68.81 L60.38,73.69 L60.38,82.31 L55.5,87.19 L50.62,82.31 L50.62,73.69 Z", fill: true, stroke: 3.5, color: INK_I },
      // Медная заливка трубки и гайки.
      { d: "M36,48 C36,34 43.5,27 53,27 C63.5,27 71,34 71,43.5 C71,50.5 66.5,53.5 60.5,57.5 C56.5,60.2 55.5,62 55.5,65", stroke: 7, color: COPPER },
      { d: "M55.5,68.81 L60.38,73.69 L60.38,82.31 L55.5,87.19 L50.62,82.31 L50.62,73.69 Z", fill: true, color: COPPER },
      // Латунный блик трубки (40%).
      { d: "M38.5,46 C38.5,36 45,29.5 53,29.5 C61.5,29.5 68.5,36 68.5,43.5 C68.5,49 65,51.5 60,54.5", stroke: 2.5, color: BRASS_CC },
      // Отверстие гайки и шлиц-крест в нём.
      { d: "M55.5,72.38 L58.13,75 L58.13,81 L55.5,83.63 L52.88,81 L52.88,75 Z", fill: true, color: INK_I },
      { d: "M55.5,73.5 L55.5,82.5", stroke: 1.5, color: COPPER },
      { d: "M50,78 L61,78", stroke: 1.5, color: COPPER },
    ],
  },
  // Киноиздание: знак вопроса (крем) с точкой-катушкой на тёмном зале
  // с плёнкой по краям и лучом проектора. 1:1 с ic_launcher_*_movies.xml.
  movies: {
    resDir: "app/src/movies/res",
    bg: HALL,
    layers: [
      // Свет зала: две «плиты» сверху (имитация градиента).
      { d: "M0,0 H108 V54 H0 Z", fill: true, color: HALL_2 },
      { d: "M40.4,0 H108 V27 H40.4 Z", fill: true, color: [0x2b, 0x25, 0x38] },
      // Луч проектора (два слоя).
      { d: "M78,0 L108,0 L108,108 L26,108 Z", fill: true, color: GOLD_DIM },
      { d: "M90,0 L108,0 L108,108 L52,108 Z", fill: true, color: GOLD_DIM2 },
      // Перфорация киноплёнки по краям.
      { d: "M0,0 H10 V108 H0 Z", fill: true, color: HALL_2 },
      { d: "M98,0 H108 V108 H98 Z", fill: true, color: HALL_2 },
      { d: "M3,6 H7 V14 H3 Z M3,22 H7 V30 H3 Z M3,38 H7 V46 H3 Z M3,54 H7 V62 H3 Z M3,70 H7 V78 H3 Z M3,86 H7 V94 H3 Z", fill: true, color: [0xe6, 0xb4, 0x2c, 0.35] },
      { d: "M101,6 H105 V14 H101 Z M101,22 H105 V30 H101 Z M101,38 H105 V46 H101 Z M101,54 H105 V62 H101 Z M101,70 H105 V78 H101 Z M101,86 H105 V94 H101 Z", fill: true, color: [0xe6, 0xb4, 0x2c, 0.35] },
      // Тень (+3,+3).
      { d: "M39,51 C39,37 46.5,30 56,30 C66.5,30 74,37 74,46.5 C74,53.5 69.5,56.5 63.5,60.5 C59.5,46.2 58.5,48 58.5,51", stroke: 15, color: [0, 0, 0, 0.3] },
      { d: "M58.5,79 m-10,0 a10,10 0 1,0 20,0 a10,10 0 1,0 -20,0", fill: true, color: [0, 0, 0, 0.3] },
      // Знак: контур (ink Movies = тёмный) + кремовая заливка.
      { d: "M36,48 C36,34 43.5,27 53,27 C63.5,27 71,34 71,43.5 C71,50.5 66.5,53.5 60.5,57.5 C56.5,43.2 55.5,45 55.5,48", stroke: 15, color: HALL },
      { d: "M36,48 C36,34 43.5,27 53,27 C63.5,27 71,34 71,43.5 C71,50.5 66.5,53.5 60.5,57.5 C56.5,43.2 55.5,45 55.5,48", stroke: 8, color: CREAM },
      // Золотой отблеск.
      { d: "M38.5,46 C38.5,36 45,29.5 53,29.5 C61.5,29.5 68.5,36 68.5,43.5 C68.5,49 65,51.5 60,54.5", stroke: 2, color: GOLD_M },
      // Катушка: корпус (HALL обводка) + золото + обод.
      { d: "M55.5,76 m-11.25,0 a11.25,11.25 0 1,0 22.5,0 a11.25,11.25 0 1,0 -22.5,0", fill: true, color: HALL },
      { d: "M55.5,76 m-10,0 a10,10 0 1,0 20,0 a10,10 0 1,0 -20,0", fill: true, color: GOLD_M },
      { d: "M55.5,76 m-11.25,0 a11.25,11.25 0 1,0 22.5,0 a11.25,11.25 0 1,0 -22.5,0 M55.5,76 m-10.25,0 a10.25,10.25 0 1,0 20.5,0 a10.25,10.25 0 1,0 -20.5,0", stroke: 0.75, color: CREAM },
      // Отверстия катушки.
      { d: "M55.5,70 m-2.6,0 a2.6,2.6 0 1,0 5.2,0 a2.6,2.6 0 1,0 -5.2,0", fill: true, color: HALL },
      { d: "M50.4,79 m-2.6,0 a2.6,2.6 0 1,0 5.2,0 a2.6,2.6 0 1,0 -5.2,0", fill: true, color: HALL },
      { d: "M60.6,79 m-2.6,0 a2.6,2.6 0 1,0 5.2,0 a2.6,2.6 0 1,0 -5.2,0", fill: true, color: HALL },
      { d: "M55.5,76 m-1.8,0 a1.8,1.8 0 1,0 3.6,0 a1.8,1.8 0 1,0 -3.6,0", fill: true, color: GOLD_M },
    ],
  },
  // Музыкальное издание: знак вопроса (тёплый белый) с точкой-винилом
  // на студийном полумраке. 1:1 с ic_launcher_*_music.xml.
  // Палитра «Студия»: менять синхронно с colors.xml.
  music: {
    resDir: "app/src/music/res",
    bg: HALL, // переиспользуем тёмный фон кинозала (студийный полумрак)
    layers: [
      // Тень (+3,+3).
      { d: "M39,51 C39,37 46.5,30 56,30 C66.5,30 74,37 74,46.5 C74,53.5 69.5,56.5 63.5,60.5 C59.5,46.2 58.5,48 58.5,51", stroke: 15, color: [0, 0, 0, 0.3] },
      { d: "M58.5,79 m-10,0 a10,10 0 1,0 20,0 a10,10 0 1,0 -20,0", fill: true, color: [0, 0, 0, 0.3] },
      // Знак: контур (тёплый белый) + латунная заливка.
      { d: "M36,48 C36,34 43.5,27 53,27 C63.5,27 71,34 71,43.5 C71,50.5 66.5,53.5 60.5,57.5 C56.5,43.2 55.5,45 55.5,48", stroke: 15, color: CREAM },
      { d: "M36,48 C36,34 43.5,27 53,27 C63.5,27 71,34 71,43.5 C71,50.5 66.5,53.5 60.5,57.5 C56.5,43.2 55.5,45 55.5,48", stroke: 8, color: [0xd4, 0xa0, 0x30] },
      // Отблеск.
      { d: "M38.5,46 C38.5,36 45,29.5 53,29.5 C61.5,29.5 68.5,36 68.5,43.5 C68.5,49 65,51.5 60,54.5", stroke: 2.5, color: CREAM },
      // Винил: обод + золотая наклейка.
      { d: "M55.5,76 m-11.25,0 a11.25,11.25 0 1,0 22.5,0 a11.25,11.25 0 1,0 -22.5,0", fill: true, color: HALL },
      { d: "M55.5,76 m-10,0 a10,10 0 1,0 20,0 a10,10 0 1,0 -20,0", fill: true, color: [0xd4, 0xa0, 0x30] },
      { d: "M55.5,76 m-11.25,0 a11.25,11.25 0 1,0 22.5,0 a11.25,11.25 0 1,0 -22.5,0 M55.5,76 m-5,0 a5,5 0 1,0 10,0 a5,5 0 1,0 -10,0", stroke: 2.5, color: CREAM },
      // Отверстие шпинделя.
      { d: "M55.5,76 m-1.8,0 a1.8,1.8 0 1,0 3.6,0 a1.8,1.8 0 1,0 -3.6,0", fill: true, color: HALL },
    ],
  },
};

// ── Альфа-слой одного элемента (сканлайны для заливки, капсулы для обводки) ──

function layerAlpha(item, size) {
  const buf = new Float32Array(size * size);
  const scale = size / VP;
  const subs = flatten(item.d);

  if (item.fill) {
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
            const inside = (xc - qx) * (xc - qx) + (yc - qy) * (yc - qy) <= r * r ||
              Math.hypot(xc - x1, yc - y1) <= r || Math.hypot(xc - x2, yc - y2) <= r;
            if (inside) buf[py * size + px] = 1;
          }
        }
      }
    }
  }
  return buf;
}

/** Площадной даунсэмплинг S×S → size×size (покрытие прямоугольников). */
function downsampleTo(buf, S, size) {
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
      out[y * size + x] = wsum > 0 ? sum / wsum : 0;
    }
  }
  return out;
}

/**
 * Собирает иконку size×size: фон издания (квадрат или вписанный круг),
 * поверх - цветные слои в порядке документа (обычный src-over).
 */
function composeIcon(size, round, bgColor, layers, master = MASTER) {
  const rgba = Buffer.alloc(size * size * 4);
  const alpha = new Float32Array(size * size);

  // Фон: круг, даунсэмпленный из мастер-буфера (мягкий край после SSA).
  const circle = new Float32Array(master * master);
  const R = master / 2;
  for (let y = 0; y < master; y++) {
    for (let x = 0; x < master; x++) {
      const dx = x + 0.5 - R, dy = y + 0.5 - R;
      circle[y * master + x] = dx * dx + dy * dy <= R * R ? 1 : 0;
    }
  }
  const bg = round ? downsampleTo(circle, master, size) : new Float32Array(size * size).fill(1);
  for (let k = 0; k < size * size; k++) {
    alpha[k] = bg[k];
    rgba[k * 4] = bgColor[0];
    rgba[k * 4 + 1] = bgColor[1];
    rgba[k * 4 + 2] = bgColor[2];
    rgba[k * 4 + 3] = Math.round(bg[k] * 255);
  }

  // Слои поверх фона. Альфа слоя умножается на маску фона: арт не должен
  // вылезать за круг в round-иконке (сетка inventions рисуется на весь
  // 108-viewport и без этого вылезала за круг).
  const layerBufs = layers.map((L) => downsampleTo(layerAlpha(L, master), master, size));
  for (const i in layerBufs) {
    const color = layers[i].color;
    const ca = color.length > 3 ? color[3] : 1;
    const buf = layerBufs[i];
    for (let k = 0; k < size * size; k++) {
      const a = buf[k] * ca * bg[k];
      if (a <= 0.001) continue;
      const dA = alpha[k];
      const outA = a + dA * (1 - a);
      if (outA <= 0.001) continue;
      rgba[k * 4] = Math.round((color[0] * a + (rgba[k * 4] * dA) * (1 - a)) / outA);
      rgba[k * 4 + 1] = Math.round((color[1] * a + (rgba[k * 4 + 1] * dA) * (1 - a)) / outA);
      rgba[k * 4 + 2] = Math.round((color[2] * a + (rgba[k * 4 + 2] * dA) * (1 - a)) / outA);
      alpha[k] = outA;
      rgba[k * 4 + 3] = Math.round(outA * 255);
    }
  }
  return rgba;
}

// ── Сборка ──

const MIPMAPS = [
  ["mipmap-mdpi", 48],
  ["mipmap-hdpi", 72],
  ["mipmap-xhdpi", 96],
  ["mipmap-xxhdpi", 144],
  ["mipmap-xxxhdpi", 192],
];

function renderEdition(name, { resDir, bg, layers }) {
  for (const [dir, size] of MIPMAPS) {
    const outDir = path.join(resDir, dir);
    fs.mkdirSync(outDir, { recursive: true });
    writePng(path.join(outDir, "ic_launcher.png"), size, size, composeIcon(size, false, bg, layers));
    writePng(path.join(outDir, "ic_launcher_round.png"), size, size, composeIcon(size, true, bg, layers));
    console.log("OK", name, dir, `${size}x${size}`);
  }

  // Превью: квадратная и круглая 256px рядом на бумажном фоне.
  const P = 256;
  const sq = composeIcon(P, false, bg, layers);
  const rd = composeIcon(P, true, bg, layers);
  const pad = 24;
  const W = pad * 3 + P * 2, H = pad * 2 + P;
  const scene = Buffer.alloc(W * H * 4);
  for (let k = 0; k < W * H; k++) {
    scene[k * 4] = 0xf6; scene[k * 4 + 1] = 0xf1; scene[k * 4 + 2] = 0xe5; scene[k * 4 + 3] = 255;
  }
  const paste = (src, ox) => {
    for (let y = 0; y < P; y++) {
      for (let x = 0; x < P; x++) {
        const s = (y * P + x) * 4;
        if (src[s + 3] === 0) continue;
        const d = ((y + pad) * W + x + ox + pad) * 4;
        const a = src[s + 3] / 255;
        scene[d] = Math.round(src[s] * a + scene[d] * (1 - a));
        scene[d + 1] = Math.round(src[s + 1] * a + scene[d + 1] * (1 - a));
        scene[d + 2] = Math.round(src[s + 2] * a + scene[d + 2] * (1 - a));
        scene[d + 3] = 255;
      }
    }
  };
  paste(sq, 0);
  paste(rd, P + pad);
  const outDir = `build/launcher-icon-${name}`;
  fs.mkdirSync(outDir, { recursive: true });
  writePng(path.join(outDir, "preview.png"), W, H, scene);
  console.log("OK", path.join(outDir, "preview.png"));

  // Стор-иконка 512×512 (витрины требуют полнокадровый квадрат 512;
  // круглая - на случай масок). Суперсэмплинг ×2 от цели.
  const SS = 512;
  writePng(path.join(outDir, "store-512.png"), SS, SS, composeIcon(SS, false, bg, layers, SS * 2));
  writePng(path.join(outDir, "store-512-round.png"), SS, SS, composeIcon(SS, true, bg, layers, SS * 2));
  console.log("OK", path.join(outDir, "store-512.png"), "512x512");
}

function main() {
  const requested = process.argv.slice(2);
  const names = requested.length ? requested : Object.keys(EDITIONS);
  for (const name of names) {
    const edition = EDITIONS[name];
    if (!edition) {
      console.error(`Неизвестное издание: ${name} (есть: ${Object.keys(EDITIONS).join(", ")})`);
      process.exitCode = 1;
      return;
    }
    renderEdition(name, edition);
  }
}

main();
