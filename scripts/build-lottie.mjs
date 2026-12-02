#!/usr/bin/env node
/**
 * Lottie-анимации по изданиям: confetti / celebration / loading.
 *
 * Генерирует bodymovin-JSON программно (без After Effects) и пишет их в
 * app/src/<edition>/res/raw/ - имена совпадают с родительскими, код
 * (R.raw.confetti и т.д.) не меняется, flavor переопределяет raw по имени.
 *
 * Издания:
 *   classic - нео-брутализм: кислотные чанки с чернильной обводкой,
 *             звезда-взрыв, кресты-искры (палитра main + accent_*).
 *   animals - «мягкий» профиль (как ui_soft_design): без обводок-контуров,
 *             мотивы лапка/лист/точка; лапа повторяет форму ic_menu_play;
 *             палитра app/src/animals/res/values/colors.xml.
 *   famous  - «слава/награда»: чернильные обводки как в classic (палитра
 *             main наследуется), мотивы звезда/лавровый венок/гирлянда.
 *   inventions - «мастерская»: чернильные обводки как в classic, палитра
 *             Industrial (медь/сталь/оранж), мотивы гайка/болт/шестигранник.
 *   movies  - «премьера»: базовые мотивы (звезда-взрыв, чанки, искры) в
 *             яркой палитре «Кинозала» — конфетти играет поверх тёмного
 *             зала, поэтому акценты светлые (не затемнённые, как в UI).
 *
 * Подмножество bodymovin, сознательно консервативное (надёжно для
 * lottie-android 6.7): shape-слои (ty 4), группы, rect/ellipse/path,
 * fill/stroke (в т.ч. цветные кольца), keyframes формата s/e с
 * per-dimension easing. Без expressions/text/images/masks/repeaters.
 *
 * Для визуальной проверки встроен мини-рендерер того же подмножества:
 * собирает кадровую ленту (PNG) в build/lottie-<edition>/ - посмотреть
 * глазами до сборки APK.
 *
 * Запуск: node scripts/build-lottie.mjs [edition ...]   (по умолчанию - все)
 */

import fs from "node:fs";
import path from "node:path";
import zlib from "node:zlib";

// ── Издания ──

const rgb = (hex) => [
  parseInt(hex.slice(1, 3), 16) / 255,
  parseInt(hex.slice(3, 5), 16) / 255,
  parseInt(hex.slice(5, 7), 16) / 255,
];

const EDITIONS = {
  classic: {
    nm: "classic",
    outDir: "app/src/classic/res/raw",
    previewDir: "build/lottie-classic",
    motif: "brutal",
    // Палитра main (accent_yellow/pink/cyan/purple/orange, ink).
    colors: {
      YELLOW: rgb("#FFD23F"), PINK: rgb("#FF6B9D"), CYAN: rgb("#3EE0D5"),
      PURPLE: rgb("#9B6BFF"), ORANGE: rgb("#FF9F1C"), INK: rgb("#171512"),
    },
  },
  animals: {
    nm: "animals",
    outDir: "app/src/animals/res/raw",
    previewDir: "build/lottie-animals",
    motif: "soft",
    // Палитра animals (accent_yellow->зелень, cyan->бирюза, pink->терракота,
    // purple->лаванда, orange); фон/чернила наследуются из main.
    colors: {
      GREEN: rgb("#6DBE45"), TEAL: rgb("#3FB8AF"), TERRA: rgb("#DE6B48"),
      LAVENDER: rgb("#8B7BD8"), ORANGE: rgb("#E98A2B"),
    },
  },
  famous: {
    nm: "famous",
    outDir: "app/src/famous/res/raw",
    previewDir: "build/lottie-famous",
    motif: "fame",
    // Палитра «Красная дорожка» - 1:1 с app/src/famous/res/values/colors.xml
    // (менять синхронно): золото/кармин/королевский синий/бархатный пурпур/
    // бронза + эспрессо-чернила. Мотивы наград: звезда, лавр, гирлянда.
    colors: {
      YELLOW: rgb("#F2B90D"), PINK: rgb("#EF476F"), CYAN: rgb("#3D6BFF"),
      PURPLE: rgb("#7B2FBF"), ORANGE: rgb("#CD7F32"), INK: rgb("#1D1712"),
    },
  },
  inventions: {
    nm: "inventions",
    outDir: "app/src/inventions/res/raw",
    previewDir: "build/lottie-inventions",
    motif: "industrial",
    // Палитра Industrial - 1:1 с app/src/inventions/res/values/colors.xml
    // (менять синхронно): медь/заводской оранж/сталь/инженерный пурпур/
    // обожжённый оранж + антрацит. Мотивы мастерской: гайки, болты,
    // шестерни, полосы-заготовки.
    colors: {
      COPPER: rgb("#FF8F00"), BLUE: rgb("#1565C0"), STEEL: rgb("#455A64"),
      PURPLE: rgb("#6A1B9A"), BURNT: rgb("#D84315"), INK: rgb("#1A1A1A"),
    },
  },
  movies: {
    nm: "movies",
    outDir: "app/src/movies/res/raw",
    previewDir: "build/lottie-movies",
    motif: "brutal", // базовые мотивы classic; палитра — своя, «премьерная»
    // Палитра «Кинозал» - 1:1 с app/src/movies/res/values/colors.xml
    // (менять синхронно). Для анимаций берём СВЕТЛЫЕ акценты палитры
    // (золото/неон/циан/бархат/оранж) — конфетти играет поверх тёмного
    // зала; чернила-light #F2ECDD читаются как контур на тёмном фоне.
    colors: {
      YELLOW: rgb("#E6B42C"), PINK: rgb("#FF6B9D"), CYAN: rgb("#4DD0E1"),
      PURPLE: rgb("#B39DDB"), ORANGE: rgb("#FF8A65"), INK: rgb("#17141F"),
    },
  },
  music: {
    nm: "music",
    outDir: "app/src/music/res/raw",
    previewDir: "build/lottie-music",
    motif: "brutal", // базовые мотивы classic; палитра — студийная
    // Палитра «Студия» - 1:1 с app/src/music/res/values/colors.xml
    // (менять синхронно). Тёмный фон: конфетти/анимации играют светлыми
    // акцентами (латунь/неон/циан/пурпур/оранж). Чернила #A0AAB8
    // читаются как контур на тёмном фоне.
    colors: {
      YELLOW: rgb("#D4A030"), PINK: rgb("#C04A6A"), CYAN: rgb("#1A8A9F"),
      PURPLE: rgb("#6A3B9A"), ORANGE: rgb("#C55A1A"), INK: rgb("#A0AAB8"),
    },
  },
};

const FR = 60; // fps во всех композициях

// ── Свойства и keyframes ──

const st = (k) => ({ a: 0, k }); // статичное значение

const LINEAR = { o: { x: [0], y: [0] }, i: { x: [1], y: [1] } };
const EASE = { o: { x: [0.42], y: [0] }, i: { x: [0.58], y: [1] } }; // easeInOut
const OUT = { o: { x: [0.16], y: [0] }, i: { x: [0.4], y: [1] } }; // easeOut
const POP = { o: { x: [0.2], y: [0] }, i: { x: [0.3], y: [1.45] } }; // с перелётом

/**
 * Кейфреймы: значения [ [t, [v...], easeIn?], ... ] - ease относится к
 * сегменту, НАЧИНАЮЩЕМУСЯ в этой точке. Формат s/e (совместим с lottie 6).
 */
function kf(points) {
  const k = points.map(([t, v, ease]) => ({
    t,
    s: v,
    ...(ease ? { i: ease.i, o: ease.o } : {}),
  }));
  for (let j = 0; j + 1 < k.length; j++) {
    k[j].e = k[j + 1].s;
    if (!k[j].i) { k[j].i = LINEAR.i; k[j].o = LINEAR.o; }
  }
  return { a: 1, k };
}

// ── Фигуры ──

const fill = (c, o = 100) => ({ ty: "fl", c: st([...c, 1]), o: st(o), r: 1, nm: "fill" });
const stroke = (c, w, o = 100) => ({
  ty: "st", c: st([...c, 1]), o: st(o), w: st(w), lc: 2, lj: 2, nm: "stroke",
});
const rectShape = (w, h) => ({ ty: "rc", d: 1, s: st([w, h]), p: st([0, 0]), r: st(0), nm: "r" });
const ellipseShape = (w, h) => ({ ty: "el", d: 1, s: st([w, h]), p: st([0, 0]), nm: "e" });

/** Замкнутый полигон по вершинам (углы без сглаживания). */
const polyShape = (pts) => ({
  ty: "sh",
  ks: st({
    i: pts.map(() => [0, 0]),
    o: pts.map(() => [0, 0]),
    v: pts,
    c: true,
  }),
  nm: "p",
});

/** Замкнутый путь с bezier-ручками (i/o - смещения от вершины). */
const curvePath = (v, i, o) => ({
  ty: "sh",
  ks: st({ i, o, v, c: true }),
  nm: "c",
});

/**
 * Лист/лепесток: две дуги, остриё сверху и снизу.
 * w - полуширина, h - полувысота.
 */
const leafPath = (w, h) => curvePath(
  [[0, -h], [0, h]],
  [[-w * 0.62, h * 0.55], [w * 0.62, -h * 0.55]],
  [[w * 0.62, h * 0.55], [-w * 0.62, -h * 0.55]],
);

/**
 * Подушка лапы: кривые из ic_menu_play.xml (viewport 24, «два верхних
 * бугра и округлый низ»), центр подушки (12, 15.1) → [0,0], масштаб k.
 */
function pawPadPath(k) {
  const cx = 12, cy = 15.1;
  // Вершины - точки (перенос + масштаб), ручки i/o - ОТНОСИТЕЛЬНЫЕ смещения
  // (только масштаб, без переноса: ручка живёт в системе своей вершины).
  const mapPt = (pts) => pts.map(([x, y]) => [(x - cx) * k, (y - cy) * k]);
  const mapVec = (pts) => pts.map(([x, y]) => [x * k, y * k]);
  return curvePath(
    mapPt([[12, 19.2], [6.7, 14.5], [9.7, 11], [12, 12.3], [14.3, 11], [17.3, 14.5]]),
    mapVec([[2.9, 0], [0, 2.6], [-1.6, 0], [-0.4, -0.7], [-1.1, 0], [0, -2.1]]),
    mapVec([[-2.9, 0], [0, -2.1], [1.1, 0], [0.4, -0.7], [1.6, 0], [0, 2.6]]),
  );
}

/**
 * Лапа целиком: подушка + 4 пальца; центр лапы (12, 12.2) → [0,0].
 * k - масштаб (габарит лапы в viewBox 24: 19.7 x 14). Боковые пальцы
 * с заливкой 80% - глубина, как в иконках меню и лаунчер-иконке.
 */
function pawGroup(color, k, { p = [0, 0] } = {}) {
  const cx = 12, cy = 12.2;
  const at = (x, y) => [(x - cx) * k, (y - cy) * k];
  return group([
    group([pawPadPath(k), fill(color)], { p: at(12, 15.1) }),
    group([ellipseShape(3.8 * k, 3.8 * k), fill(color)], { p: at(7.7, 7.1) }),
    group([ellipseShape(3.8 * k, 3.8 * k), fill(color)], { p: at(16.3, 7.1) }),
    group([ellipseShape(3.1 * k, 3.1 * k), fill(color, 80)], { p: at(3.7, 11) }),
    group([ellipseShape(3.1 * k, 3.1 * k), fill(color, 80)], { p: at(20.3, 11) }),
  ], { p });
}

/** Четырёхлучевая искра-звёздочка (вогнутый ромб). r - радиус, d - талия. */
const sparklePath = (r, d = Math.round(r * 0.16)) => polyShape([
  [0, -r], [d, -d], [r, 0], [d, d], [0, r], [-d, d], [-r, 0], [-d, -d],
]);

/** Правильный шестиугольник «плоским верхом» (как у гайки). r - радиус. */
const hexShape = (r) => {
  const pts = [];
  for (let i = 0; i < 6; i++) {
    const a = (Math.PI / 3) * i;
    pts.push([Math.round(Math.cos(a) * r * 100) / 100, Math.round(Math.sin(a) * r * 100) / 100]);
  }
  return polyShape(pts);
};

/**
 * Гайка: шестиугольник с чернильным контуром; у крупных - тёмное
 * отверстие и шлиц-крест (как точка-гайка в лаунчер-иконке inventions).
 * Мелкие - сплошные (отверстие замыливается в анимации).
 */
function nutGroup(color, ink, r, { p = [0, 0], rot = st(0) } = {}) {
  const hole = r * 0.52;
  const items = [group([hexShape(r), fill(color), stroke(ink, Math.max(4, r * 0.16))])];
  if (r >= 24) {
    items.push(group([hexShape(hole), fill(ink)]));
    items.push(group([rectShape(hole * 2.2, r * 0.14), fill(color)]));
    items.push(group([rectShape(r * 0.14, hole * 2.2), fill(color)]));
  }
  return group(items, { p, r: rot });
}

/**
 * Группа фигур: items = [shape..., paint...], позиция/поворот/масштаб -
 * transform группы (вокруг собственного якоря [0,0]).
 */
function group(items, { p = [0, 0], r = st(0), s = st([100, 100]), o = st(100) } = {}) {
  return {
    ty: "gr",
    nm: "g",
    it: [
      ...items,
      { ty: "tr", p: st(p), a: st([0, 0]), s, r, o, nm: "tr" },
    ],
  };
}

/** Слой с фигурами. ks = {p, r, s, o} свойства transform'а слоя. */
function shapeLayer(nm, shapes, ks, { ip = 0, op, ind }) {
  return {
    ddd: 0, ind, ty: 4, nm, sr: 1,
    ks: {
      o: ks.o ?? st(100),
      r: ks.r ?? st(0),
      p: ks.p ?? st([0, 0]),
      a: ks.a ?? st([0, 0]),
      s: ks.s ?? st([100, 100]),
    },
    ao: 0,
    shapes,
    ip, op, st: 0, bm: 0,
  };
}

const composition = (nm, w, h, frames, layers) => ({
  v: "5.9.6", fr: FR, ip: 0, op: frames, w, h, nm, ddd: 0,
  assets: [], layers,
});

// ═══════════════════════════════════════════════════════════════════
// loading: 256x256, 90 кадров (1.5 c), бесконечный цикл.
//   classic: пульсирующая чернильная точка + 3 кислотных квадрата с
//     обводкой на орбите; квадраты контр-вращением держатся прямо;
//     всё линейно и замкнуто (360 = 0), цикл без щелчка.
//   animals: лапа (зелень) с мягким пульсом + 3 гладкие точки на орбите
//     (круг симметричен - контр-вращение не нужно).
// ═══════════════════════════════════════════════════════════════════

function buildLoading(E) {
  const C = 128, R = 74, T = 90;
  const layers = [];

  if (E.motif === "industrial") {
    const { COPPER, BLUE, STEEL, BURNT, INK } = E.colors;

    // Центр: гайка с мягким пульсом (замкнутый цикл).
    layers.push(shapeLayer("nut", [
      nutGroup(COPPER, INK, 26, { p: [C, C] }),
    ], {
      s: kf([
        [0, [100, 100], EASE],
        [45, [86, 86], EASE],
        [90, [100, 100]],
      ]),
    }, { ip: 0, op: T, ind: 1 }));

    // Орбита: три болта-шестигранника, контр-вращение держит их ровно.
    [STEEL, BLUE, BURNT].forEach((color, i) => {
      const phase = i * 120;
      layers.push(shapeLayer(`bolt${i}`, [
        group([
          group([
            hexShape(16),
            fill(color),
            stroke(INK, 5),
          ], { p: [C + R, C], r: kf([[0, [0], LINEAR], [T, [-360]]]) }),
        ], { r: kf([[0, [phase + 360], LINEAR], [T, [phase]]]) }),
      ], {}, { ip: 0, op: T, ind: layers.length + 1 }));
    });
  } else if (E.motif === "soft") {
    const { GREEN, TEAL, TERRA, LAVENDER } = E.colors;

    // Центр: лапа с мягким пульсом (замкнутый цикл).
    layers.push(shapeLayer("paw", [
      pawGroup(GREEN, 3.2, { p: [C, C] }),
    ], {
      s: kf([
        [0, [100, 100], EASE],
        [45, [88, 88], EASE],
        [90, [100, 100]],
      ]),
    }, { ip: 0, op: T, ind: 1 }));

    [TEAL, TERRA, LAVENDER].forEach((color, i) => {
      const phase = i * 120;
      // Орбита: внешняя группа вращается 0..360 (линейно), точка riding spin.
      layers.push(shapeLayer(`dot${i}`, [
        group([
          group([ellipseShape(26, 26), fill(color)], { p: [C + R, C] }),
        ], { r: kf([[0, [phase + 360], LINEAR], [T, [phase]]]) }),
      ], {}, { ip: 0, op: T, ind: layers.length + 1 }));
    });
  } else {
    const { YELLOW, PINK, CYAN, INK } = E.colors;

    // Центр: чернильная точка с мягким пульсом (замкнутый цикл).
    layers.push(shapeLayer("core", [
      group([
        ellipseShape(34, 34),
        fill(INK),
      ], { p: [C, C] }),
    ], {
      s: kf([
        [0, [100, 100], EASE],
        [45, [82, 82], EASE],
        [90, [100, 100]],
      ]),
    }, { ip: 0, op: T, ind: 1 }));

    [YELLOW, PINK, CYAN].forEach((color, i) => {
      const phase = (i * 120);
      // Орбита: группа вращается 0..360 (линейно), квадрат внутри контр-вращается.
      layers.push(shapeLayer(`arm${i}`, [
        group([
          group([
            rectShape(30, 30),
            fill(color),
            stroke(INK, 7),
          ], { p: [C + R, C], r: kf([[0, [0], LINEAR], [T, [-360]]]) }),
        ], { r: kf([[0, [phase + 360], LINEAR], [T, [phase]]]) }),
      ], {}, { ip: 0, op: T, ind: layers.length + 1 }));
    });
  }

  return composition(E.nm, 256, 256, T, layers);
}

// ═══════════════════════════════════════════════════════════════════
// confetti: 512x512, 132 кадра (2.2 c), один прогон.
//   classic: 26 кислотных чанков (полосы/квадраты/треугольники) с
//     чернильной обводкой сыплются сверху с разных высот, покачиваясь
//     по x и крутясь.
//   animals: 26 мягких мотивов (лапки/листики/точки) без обводок в
//     палитре издания; динамика та же.
// К 125-му кадру (95%) всё за пределами канваса - колбэк срабатывает
// на пустом экране.
// ═══════════════════════════════════════════════════════════════════

function buildConfetti(E) {
  const W = 512, T = 132;
  // Детерминированный «рандом» - правки дизайна воспроизводимы.
  let seed = 7;
  const rnd = (min, max) => {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return min + (seed / 2147483648) * (max - min);
  };

  const palette = E.motif === "industrial"
    ? [E.colors.COPPER, E.colors.BLUE, E.colors.STEEL, E.colors.PURPLE, E.colors.BURNT]
    : E.motif === "soft"
      ? [E.colors.GREEN, E.colors.TEAL, E.colors.TERRA, E.colors.LAVENDER, E.colors.ORANGE]
      : [E.colors.YELLOW, E.colors.PINK, E.colors.CYAN, E.colors.PURPLE, E.colors.ORANGE];
  const inkStroke = E.motif === "brutal";

  const pieces = [];
  for (let i = 0; i < 26; i++) {
    const kind = i % 3; // 0 полоса/лист, 1 квадрат/лапка, 2 треугольник/точка
    const color = palette[i % palette.length];
    const x0 = rnd(24, W - 24);
    const y0 = -50 - rnd(0, 240);
    const t0 = rnd(0, 14);
    const fall = rnd(92, 116);
    const sway = rnd(-70, 70);
    const rot = rnd(-420, 420) * (i % 2 ? 1 : -1);

    let shapes;
    if (E.motif === "industrial") {
      let shape;
      if (kind === 0) shape = rectShape(14, 34); // полоса-заготовка
      else if (kind === 1) shape = hexShape(13); // гайка
      else shape = polyShape([[0, -16], [15, 12], [-15, 12]]); // клин
      shapes = [group([shape, fill(color), stroke(E.colors.INK, 5)])];
    } else if (E.motif === "soft") {
      const tilt = rnd(-40, 40);
      if (kind === 0) shapes = [group([leafPath(11, 19), fill(color)], { r: st(tilt) })];
      else if (kind === 1) shapes = [pawGroup(color, 1.5, { r: st(tilt) })];
      else shapes = [group([ellipseShape(20, 20), fill(color)])];
    } else {
      const inkW = 6;
      let shape;
      if (kind === 0) shape = rectShape(14, 34);
      else if (kind === 1) shape = rectShape(24, 24);
      else shape = polyShape([[0, -16], [15, 12], [-15, 12]]);
      shapes = [group([shape, fill(color), stroke(E.colors.INK, inkW)])];
    }

    pieces.push(shapeLayer(`p${i}`, shapes, {
      p: kf([
        [t0, [x0, y0]],
        [t0 + fall, [x0 + sway, 620]],
      ]),
      r: kf([[t0, [rnd(0, 360)], LINEAR], [t0 + fall, [rot]]]),
    }, { ip: 0, op: T, ind: i + 1 }));
  }
  return composition(E.nm, W, W, T, pieces);
}

// ═══════════════════════════════════════════════════════════════════
// celebration: 512x512, 102 кадра (1.7 c), один прогон.
//   classic: кислотная звезда с чернильной обводкой выстреливает с
//     перелётом, эхом вторая (розовая), две чернильные кольца расходятся
//     и тают, 12 чанков разлетаются и гаснут, искры-кресты по углам,
//     финальный коллапс звезды к 100-му кадру.
//   animals: зелёная лапа выстреливает с перелётом и мягким покачиванием,
//     два цветных кольца (бирюза/терракота), 12 мягких мотивов разлетаются,
//     искры-звёздочки по углам; финальный коллапс тот же.
// ═══════════════════════════════════════════════════════════════════

function buildCelebration(E) {
  const C = 256, T = 102;
  const layers = [];

  if (E.motif === "industrial") {
    const { COPPER, BLUE, STEEL, PURPLE, BURNT, INK } = E.colors;
    const ACCENTS = [COPPER, BLUE, STEEL, PURPLE, BURNT];

    // Гайка-герой: выстрел с перелётом, лёгкий доворот, коллапс в конце.
    // Позиция в самой группе (как у звезды classic): слой отображает
    // [C,C] -> a=[C,C] -> p=[C,C].
    layers.push(shapeLayer("nut", [
      nutGroup(COPPER, INK, 88, { p: [C, C] }),
    ], {
      p: st([C, C]),
      a: st([C, C]),
      s: kf([
        [4, [0, 0], POP],
        [16, [118, 118], EASE],
        [26, [100, 100]],
        [88, [100, 100]],
        [100, [0, 0]],
      ]),
      r: kf([
        [4, [-20], OUT],
        [26, [10]],
      ]),
    }, { ip: 0, op: T, ind: 1 }));

    // Кольца: сталь и обожжённый оранж, расширяются и тают.
    [[7, 24, 64, STEEL], [15, 34, 78, BURNT]].forEach(([t0, grow, fadeEnd, color]) => {
      layers.push(shapeLayer(`ring${t0}`, [
        group([
          ellipseShape(150, 150),
          stroke(color, 8),
        ], { p: [C, C] }),
      ], {
        p: st([C, C]),
        a: st([C, C]),
        s: kf([
          [t0, [12, 12], OUT],
          [grow, [190, 190], EASE],
          [fadeEnd, [235, 235]],
        ]),
        o: kf([
          [t0, [100]],
          [fadeEnd - 14, [100]],
          [fadeEnd, [0]],
        ]),
      }, { ip: 0, op: T, ind: layers.length + 1 }));
    });

    // Чанки: гайки/клинья/полосы разлетаются по 12 направлениям.
    for (let i = 0; i < 12; i++) {
      const a = (Math.PI * 2 * i) / 12 + 0.26;
      const dist = 168 + (i % 3) * 42;
      const x1 = C + Math.cos(a) * dist, y1 = C + Math.sin(a) * dist;
      const t0 = 5 + (i % 4) * 2;
      const kind = i % 3;
      const shape = kind === 0
        ? hexShape(10)
        : kind === 1
          ? polyShape([[0, -12], [12, 10], [-12, 10]])
          : rectShape(10, 28);
      layers.push(shapeLayer(`bit${i}`, [
        group([shape, fill(ACCENTS[i % ACCENTS.length]), stroke(INK, 5)]),
      ], {
        p: kf([
          [t0, [C, C]],
          [t0 + 34, [x1, y1], OUT],
          [t0 + 56, [x1 + Math.cos(a) * 26, y1 + Math.sin(a) * 26 + 30], EASE],
        ]),
        s: kf([[t0, [40, 40], POP], [t0 + 22, [100, 100], EASE], [t0 + 56, [70, 70]]]),
        o: kf([
          [t0 + 40, [100]],
          [t0 + 66, [0]],
        ]),
        r: kf([[t0, [i * 30 - 180], LINEAR], [t0 + 62, [i * 30 - 180 + (i % 2 ? 300 : -300)]]]),
      }, { ip: 0, op: T, ind: layers.length + 1 }));
    }

    // Искры-кресты по углам: поп-масштаб со звоном.
    [[96, 96, 10], [416, 110, 22], [104, 402, 16], [408, 398, 28]].forEach(([x, y, t0]) => {
      layers.push(shapeLayer(`spark${t0}`, [
        group([
          polyShape([[-5, -22], [5, -22], [5, -5], [22, -5], [22, 5], [5, 5], [5, 22], [-5, 22], [-5, 5], [-22, 5], [-22, -5], [-5, -5]]),
          fill(INK),
        ], { p: [x, y] }),
      ], {
        s: kf([
          [t0, [0, 0], POP],
          [t0 + 14, [100, 100], EASE],
          [t0 + 34, [0, 0]],
        ]),
        r: kf([[t0, [0], EASE], [t0 + 34, [90]]]),
      }, { ip: 0, op: T, ind: layers.length + 1 }));
    });
  } else if (E.motif === "soft") {
    const { GREEN, TEAL, TERRA, LAVENDER, ORANGE } = E.colors;
    const accents = [GREEN, TEAL, TERRA, LAVENDER, ORANGE];

    // Лапа: выстрел с перелётом, мягкое покачивание, коллапс в конце.
    // k=6.4: габарит ~126x90 - сопоставим с звездой classic (192) по массе
    // в кадре, но без «блоба» на весь канвас.
    layers.push(shapeLayer("paw", [
      pawGroup(GREEN, 6.4),
    ], {
      p: st([C, C]),
      a: st([0, 0]),
      s: kf([
        [4, [0, 0], POP],
        [16, [118, 118], EASE],
        [26, [100, 100]],
        [88, [100, 100]],
        [100, [0, 0]],
      ]),
      r: kf([
        [4, [-8], OUT],
        [26, [6]],
      ]),
    }, { ip: 0, op: T, ind: 1 }));

    // Кольца: цветные (не чернильные), расширяются и тают, второе с задержкой.
    [[7, 24, 64, TEAL], [15, 34, 78, TERRA]].forEach(([t0, grow, fadeEnd, color]) => {
      layers.push(shapeLayer(`ring${t0}`, [
        group([
          ellipseShape(150, 150),
          stroke(color, 8),
        ], { p: [C, C] }),
      ], {
        p: st([C, C]),
        a: st([C, C]),
        s: kf([
          [t0, [12, 12], OUT],
          [grow, [190, 190], EASE],
          [fadeEnd, [235, 235]],
        ]),
        o: kf([
          [t0, [100]],
          [fadeEnd - 14, [100]],
          [fadeEnd, [0]],
        ]),
      }, { ip: 0, op: T, ind: layers.length + 1 }));
    });

    // Мотивы: разлетаются из центра по 12 направлениям, крутятся и гаснут.
    for (let i = 0; i < 12; i++) {
      const a = (Math.PI * 2 * i) / 12 + 0.26;
      const dist = 168 + (i % 3) * 42;
      const x1 = C + Math.cos(a) * dist, y1 = C + Math.sin(a) * dist;
      const t0 = 5 + (i % 4) * 2;
      const color = accents[i % accents.length];
      const kind = i % 3;
      const shapes = kind === 0
        ? [group([ellipseShape(18, 18), fill(color)])]
        : kind === 1
          ? [group([leafPath(9, 15), fill(color)], { r: st(i * 30) })]
          : [pawGroup(color, 1.1, { r: st(i * 30 - 90) })];
      layers.push(shapeLayer(`bit${i}`, shapes, {
        p: kf([
          [t0, [C, C]],
          [t0 + 34, [x1, y1], OUT],
          [t0 + 56, [x1 + Math.cos(a) * 26, y1 + Math.sin(a) * 26 + 30], EASE],
        ]),
        s: kf([[t0, [40, 40], POP], [t0 + 22, [100, 100], EASE], [t0 + 56, [70, 70]]]),
        o: kf([
          [t0 + 40, [100]],
          [t0 + 66, [0]],
        ]),
        r: kf([[t0, [i * 30 - 180], LINEAR], [t0 + 62, [i * 30 - 180 + (i % 2 ? 300 : -300)]]]),
      }, { ip: 0, op: T, ind: layers.length + 1 }));
    }

    // Искры-звёздочки по углам: поп-масштаб со звоном.
    [[96, 96, 10, ORANGE], [416, 110, 22, TEAL], [104, 402, 16, LAVENDER], [408, 398, 28, TERRA]]
      .forEach(([x, y, t0, color]) => {
        layers.push(shapeLayer(`spark${t0}`, [
          group([
            sparklePath(22),
            fill(color),
          ], { p: [x, y] }),
        ], {
          s: kf([
            [t0, [0, 0], POP],
            [t0 + 14, [100, 100], EASE],
            [t0 + 34, [0, 0]],
          ]),
          r: kf([[t0, [0], EASE], [t0 + 34, [90]]]),
        }, { ip: 0, op: T, ind: layers.length + 1 }));
      });
  } else {
    const { YELLOW, PINK, CYAN, PURPLE, ORANGE, INK } = E.colors;
    const ACCENTS = [YELLOW, PINK, CYAN, PURPLE, ORANGE];

    const starPts = (rOut, rIn, n = 8) => {
      const pts = [];
      for (let i = 0; i < n * 2; i++) {
        const a = (Math.PI * i) / n - Math.PI / 2;
        pts.push([Math.cos(a) * (i % 2 ? rIn : rOut), Math.sin(a) * (i % 2 ? rIn : rOut)]);
      }
      return pts;
    };

    // Звезда: выстрел с перелётом, лёгкий доворот, коллапс в конце.
    layers.push(shapeLayer("star", [
      group([
        polyShape(starPts(96, 42)),
        fill(YELLOW),
        stroke(INK, 9),
        group([
          polyShape(starPts(44, 20, 6)),
          fill(PINK),
        ], { r: st(22) }),
      ], { p: [C, C] }),
    ], {
      p: st([C, C]),
      a: st([C, C]),
      s: kf([
        [4, [0, 0], POP],
        [16, [118, 118], EASE],
        [26, [100, 100]],
        [88, [100, 100]],
        [100, [0, 0]],
      ]),
      r: kf([
        [4, [-30], OUT],
        [26, [8]],
      ]),
    }, { ip: 0, op: T, ind: 1 }));

    // Кольца: расширяются и тают, второе с задержкой.
    [[7, 24, 64], [15, 34, 78]].forEach(([t0, grow, fadeEnd], i) => {
      layers.push(shapeLayer(`ring${i}`, [
        group([
          ellipseShape(150, 150),
          stroke(INK, 7),
        ], { p: [C, C] }),
      ], {
        p: st([C, C]),
        a: st([C, C]),
        s: kf([
          [t0, [12, 12], OUT],
          [grow, [190, 190], EASE],
          [fadeEnd, [235, 235]],
        ]),
        o: kf([
          [t0, [100]],
          [fadeEnd - 14, [100]],
          [fadeEnd, [0]],
        ]),
      }, { ip: 0, op: T, ind: layers.length + 1 }));
    });

    // Чанки: разлетаются из центра по 12 направлениям, крутятся и гаснут.
    for (let i = 0; i < 12; i++) {
      const a = (Math.PI * 2 * i) / 12 + 0.26;
      const dist = 168 + (i % 3) * 42;
      const x1 = C + Math.cos(a) * dist, y1 = C + Math.sin(a) * dist;
      const t0 = 5 + (i % 4) * 2;
      const kind = i % 3;
      const shape = kind === 0
        ? rectShape(16, 16)
        : kind === 1
          ? polyShape([[0, -12], [12, 10], [-12, 10]])
          : rectShape(10, 28);
      layers.push(shapeLayer(`bit${i}`, [
        group([shape, fill(ACCENTS[i % ACCENTS.length]), stroke(INK, 5)]),
      ], {
        p: kf([
          [t0, [C, C]],
          [t0 + 34, [x1, y1], OUT],
          [t0 + 56, [x1 + Math.cos(a) * 26, y1 + Math.sin(a) * 26 + 30], EASE],
        ]),
        s: kf([[t0, [40, 40], POP], [t0 + 22, [100, 100], EASE], [t0 + 56, [70, 70]]]),
        o: kf([
          [t0 + 40, [100]],
          [t0 + 66, [0]],
        ]),
        r: kf([[t0, [i * 30 - 180], LINEAR], [t0 + 62, [i * 30 - 180 + (i % 2 ? 300 : -300)]]]),
      }, { ip: 0, op: T, ind: layers.length + 1 }));
    }

    // Искры-кресты по углам: поп-масштаб со звоном.
    [[96, 96, 10], [416, 110, 22], [104, 402, 16], [408, 398, 28]].forEach(([x, y, t0]) => {
      layers.push(shapeLayer(`spark${t0}`, [
        group([
          polyShape([[-5, -22], [5, -22], [5, -5], [22, -5], [22, 5], [5, 5], [5, 22], [-5, 22], [-5, 5], [-22, 5], [-22, -5], [-5, -5]]),
          fill(INK),
        ], { p: [x, y] }),
      ], {
        s: kf([
          [t0, [0, 0], POP],
          [t0 + 14, [100, 100], EASE],
          [t0 + 34, [0, 0]],
        ]),
        r: kf([[t0, [0], EASE], [t0 + 34, [90]]]),
      }, { ip: 0, op: T, ind: layers.length + 1 }));
    });
  }

  return composition(E.nm, 512, 512, T, layers);
}

// ═══════════════════════════════════════════════════════════════════
// famous (мотив «слава/награда»): палитра наследует main, чернильные
// обводки как в classic (издание в том же нео-брутализме), но мотивы -
// наградные: звезда, лавровый венок, маркизная гирлянда.
// ═══════════════════════════════════════════════════════════════════

// loading: 256x256, 96 кадров (1.6 c), бесконечный цикл. Маркизная
// гирлянда: 8 «лампочек» по кругу, волна яркости бежит по кольцу
// (период 12 = 96/8 - цикл бесшовный). В центре пульсирует звезда.
function buildLoadingFame(E) {
  const { YELLOW, INK } = E.colors;
  const C = 128, R = 74, T = 96, N = 8;
  const layers = [];

  // Центр: звезда с мягким пульсом (замкнутый цикл).
  layers.push(shapeLayer("star", [
    group([
      sparklePath(30, 8),
      fill(YELLOW),
      stroke(INK, 6),
    ], { p: [C, C] }),
  ], {
    s: kf([
      [0, [100, 100], EASE],
      [48, [86, 86], EASE],
      [96, [100, 100]],
    ]),
  }, { ip: 0, op: T, ind: 1 }));

  for (let i = 0; i < N; i++) {
    const d = i * (T / N); // пик яркости лампочки
    // Волна: разгон 12 кадров - пик - спад 12 - тишина до своего пика.
    // Лампочки 0 и 1 - граничные случаи раскладки фазы на [0, T].
    const o = i === 0
      ? kf([[0, [100], LINEAR], [12, [30], LINEAR], [84, [30], LINEAR], [96, [100], LINEAR]])
      : i === 1
        ? kf([[0, [30], LINEAR], [12, [100], LINEAR], [24, [30], LINEAR], [96, [30]]])
        : kf([[0, [30]], [d - 12, [30], LINEAR], [d, [100], LINEAR], [d + 12, [30], LINEAR], [96, [30]]]);
    layers.push(shapeLayer(`bulb${i}`, [
      group([
        group([
          ellipseShape(24, 24),
          fill(YELLOW),
          stroke(INK, 6),
        ], { p: [C + R, C] }),
      ], { r: st(i * (360 / N)) }),
    ], { o }, { ip: 0, op: T, ind: layers.length + 1 }));
  }

  return composition(E.nm, 256, 256, T, layers);
}

// confetti: 512x512, 132 кадра (2.2 c), один прогон. «Золотой дождь
// славы»: четырёхлучевые звёзды (жёлтый/оранж), лавровые листья и
// кислотные ленты с чернильной обводкой; динамика падения общая.
function buildConfettiFame(E) {
  const { YELLOW, ORANGE, PINK, CYAN, PURPLE, INK } = E.colors;
  const W = 512, T = 132;
  // Свой seed - рисунок падения не совпадает с classic/animals.
  let seed = 11;
  const rnd = (min, max) => {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return min + (seed / 2147483648) * (max - min);
  };

  const strips = [PINK, CYAN, PURPLE, ORANGE];
  const pieces = [];
  for (let i = 0; i < 26; i++) {
    const kind = i % 3; // 0 звезда, 1 лавровый лист, 2 лента
    const color = kind === 0
      ? (i % 2 ? YELLOW : ORANGE)
      : kind === 1
        ? (i % 2 ? ORANGE : YELLOW)
        : strips[i % strips.length];
    const x0 = rnd(24, W - 24);
    const y0 = -50 - rnd(0, 240);
    const t0 = rnd(0, 14);
    const fall = rnd(92, 116);
    const sway = rnd(-70, 70);
    const rot = rnd(-420, 420) * (i % 2 ? 1 : -1);

    let shapes;
    if (kind === 0) shapes = [group([sparklePath(16, 5), fill(color), stroke(INK, 5)])];
    else if (kind === 1) shapes = [group([leafPath(10, 18), fill(color), stroke(INK, 5)], { r: st(rnd(-40, 40)) })];
    else shapes = [group([rectShape(12, 30), fill(color), stroke(INK, 5)])];

    pieces.push(shapeLayer(`p${i}`, shapes, {
      p: kf([
        [t0, [x0, y0]],
        [t0 + fall, [x0 + sway, 620]],
      ]),
      r: kf([[t0, [rnd(0, 360)], LINEAR], [t0 + fall, [rot]]]),
    }, { ip: 0, op: T, ind: i + 1 }));
  }
  return composition(E.nm, W, W, T, pieces);
}

// celebration: 512x512, 102 кадра (1.7 c), один прогон. «Церемония
// награждения»: звезда выстреливает в центре, к ней снизу собираются
// две лавровые ветви (листья-pop по очереди), цветные кольца расходятся,
// 10 чанков разлетаются, звёздочки-вспышки по углам; к 100-му кадру
// всё гаснет - колбэк срабатывает на пустом экране.
function buildCelebrationFame(E) {
  const { YELLOW, PINK, CYAN, PURPLE, ORANGE, INK } = E.colors;
  const ACCENTS = [YELLOW, PINK, CYAN, PURPLE, ORANGE];
  const C = 256, T = 102;
  const layers = [];

  // Звезда-герой: выстрел с перелётом, лёгкий доворот, коллапс в конце.
  layers.push(shapeLayer("star", [
    group([
      sparklePath(64, 14),
      fill(YELLOW),
      stroke(INK, 8),
      group([sparklePath(30, 8), fill(PINK)], { r: st(45) }),
    ], { p: [C, C] }),
  ], {
    p: st([C, C]),
    a: st([C, C]),
    s: kf([
      [4, [0, 0], POP],
      [16, [118, 118], EASE],
      [26, [100, 100]],
      [88, [100, 100]],
      [100, [0, 0]],
    ]),
    r: kf([
      [4, [-20], OUT],
      [26, [10]],
    ]),
  }, { ip: 0, op: T, ind: 1 }));

  // Кольца: цветные (розовое и циановое), расширяются и тают.
  [[7, 24, 64, PINK], [15, 34, 78, CYAN]].forEach(([t0, grow, fadeEnd, color]) => {
    layers.push(shapeLayer(`ring${t0}`, [
      group([
        ellipseShape(150, 150),
        stroke(color, 7),
      ], { p: [C, C] }),
    ], {
      p: st([C, C]),
      a: st([C, C]),
      s: kf([
        [t0, [12, 12], OUT],
        [grow, [190, 190], EASE],
        [fadeEnd, [235, 235]],
      ]),
      o: kf([
        [t0, [100]],
        [fadeEnd - 14, [100]],
        [fadeEnd, [0]],
      ]),
    }, { ip: 0, op: T, ind: layers.length + 1 }));
  });

  // Лавровые ветви: по 7 золотых листьев на дуге R=172, собираются
  // снизу вверх (pop с перелётом), в конце гаснут вместе со звездой.
  // Углы в y-вниз системе: 90° = низ круга. Левая ветвь 100°->245°,
  // правая зеркальная 80°->-65°; rot листа = th-180 / th (tip по ходу ветви).
  const RW = 172;
  const branch = (mirror) => {
    for (let i = 0; i < 7; i++) {
      const t = i / 6;
      const thDeg = mirror ? 80 - t * 145 : 100 + t * 145;
      const th = (thDeg * Math.PI) / 180;
      const x = C + Math.cos(th) * RW;
      const y = C + Math.sin(th) * RW;
      const rot = mirror ? thDeg : thDeg - 180;
      const t0 = 18 + i * 3;
      layers.push(shapeLayer(`leaf${mirror ? "r" : "l"}${i}`, [
        group([
          leafPath(13, 24),
          fill(YELLOW),
          stroke(INK, 5),
        ]),
      ], {
        p: st([x, y]),
        r: st(rot),
        s: kf([
          [t0, [0, 0], POP],
          [t0 + 12, [110, 110], EASE],
          [t0 + 20, [100, 100]],
        ]),
        o: kf([
          [86, [100]],
          [100, [0]],
        ]),
      }, { ip: 0, op: T, ind: layers.length + 1 }));
    }
  };
  branch(false);
  branch(true);

  // Чанки: разлетаются из центра по 10 направлениям, крутятся и гаснут.
  for (let i = 0; i < 10; i++) {
    const a = (Math.PI * 2 * i) / 10 + 0.31;
    const dist = 172 + (i % 3) * 40;
    const x1 = C + Math.cos(a) * dist, y1 = C + Math.sin(a) * dist;
    const t0 = 26 + (i % 4) * 2;
    const kind = i % 3;
    const shape = kind === 0
      ? rectShape(14, 14)
      : kind === 1
        ? sparklePath(11, 3)
        : rectShape(9, 26);
    layers.push(shapeLayer(`bit${i}`, [
      group([shape, fill(ACCENTS[i % ACCENTS.length]), stroke(INK, 5)]),
    ], {
      p: kf([
        [t0, [C, C]],
        [t0 + 32, [x1, y1], OUT],
        [t0 + 54, [x1 + Math.cos(a) * 24, y1 + Math.sin(a) * 24 + 28], EASE],
      ]),
      s: kf([[t0, [40, 40], POP], [t0 + 20, [100, 100], EASE], [t0 + 54, [70, 70]]]),
      o: kf([
        [t0 + 38, [100]],
        [t0 + 62, [0]],
      ]),
      r: kf([[t0, [i * 36 - 180], LINEAR], [t0 + 58, [i * 36 - 180 + (i % 2 ? 300 : -300)]]]),
    }, { ip: 0, op: T, ind: layers.length + 1 }));
  }

  // Звёздочки-вспышки по углам: поп-масштаб со звоном.
  [[96, 96, 10, YELLOW], [416, 110, 22, PINK], [104, 402, 16, CYAN], [408, 398, 28, ORANGE]]
    .forEach(([x, y, t0, color]) => {
      layers.push(shapeLayer(`spark${t0}`, [
        group([
          sparklePath(22, 5),
          fill(color),
          stroke(INK, 5),
        ], { p: [x, y] }),
      ], {
        s: kf([
          [t0, [0, 0], POP],
          [t0 + 14, [100, 100], EASE],
          [t0 + 34, [0, 0]],
        ]),
        r: kf([[t0, [0], EASE], [t0 + 34, [90]]]),
      }, { ip: 0, op: T, ind: layers.length + 1 }));
    });

  return composition(E.nm, 512, 512, T, layers);
}

// ── Запись в flavor ──

const buildersFor = (E) => (E.motif === "fame"
  ? { confetti: buildConfettiFame, celebration: buildCelebrationFame, loading: buildLoadingFame }
  : { confetti: buildConfetti, celebration: buildCelebration, loading: buildLoading });

const BUILDS = (E) => {
  const builders = buildersFor(E);
  return [
    { name: "confetti", json: builders.confetti(E) },
    { name: "celebration", json: builders.celebration(E) },
    { name: "loading", json: builders.loading(E) },
  ];
};

const requested = process.argv.slice(2);
const names = requested.length ? requested : Object.keys(EDITIONS);

// ── Мини-рендерер подмножества: кадровая лента для визуальной проверки ──

function bezX(x1, y1, x2, y2, u) {
  // Решает x(u)=target подбором (Ньютон + бисекция), возвращает y(u).
  const f = (t, k1, k2) => ((3 * t * (1 - t) ** 2 * k1) + (3 * t ** 2 * (1 - t) * k2) + t ** 3);
  let lo = 0, hi = 1, t = u;
  for (let j = 0; j < 30; j++) {
    const vx = f(t, x1, x2);
    if (Math.abs(vx - u) < 1e-5) break;
    if (vx < u) lo = t; else hi = t;
    t = (lo + hi) / 2;
  }
  return f(t, y1, y2);
}

/** Значение свойства в момент t: статичное или кейфреймы (s/e + easing). */
function propValue(prop, t) {
  if (!prop || prop.a === 0) return Array.isArray(prop?.k) ? prop.k.slice() : [prop?.k ?? 0];
  const kfs = prop.k;
  if (t <= kfs[0].t) return kfs[0].s.slice();
  if (t >= kfs[kfs.length - 1].t) return kfs[kfs.length - 1].s.slice();
  let j = 0;
  while (j + 1 < kfs.length && kfs[j + 1].t < t) j++;
  const A = kfs[j], B = kfs[j + 1];
  const span = B.t - A.t || 1;
  const u = (t - A.t) / span;
  const ox = A.o?.x?.[0] ?? 0, oy = A.o?.y?.[0] ?? 0;
  const ix = A.i?.x?.[0] ?? 1, iy = A.i?.y?.[0] ?? 1;
  const e = bezX(ox, oy, ix, iy, u);
  return A.s.map((v, d) => v + ((B.s[d] ?? v) - v) * e);
}

/** Полигон lottie-пути: v/i/o, замкнутый. */
function flattenLottiePath(ksData) {
  const { v, i, o, c } = ksData;
  const pts = [];
  const n = v.length;
  const lim = c ? n : n - 1;
  for (let j = 0; j < lim; j++) {
    const a = v[j], b = v[(j + 1) % n];
    const c1 = [a[0] + o[j][0], a[1] + o[j][1]];
    const c2 = [b[0] + i[(j + 1) % n][0], b[1] + i[(j + 1) % n][1]];
    const straight = (c1[0] === a[0] && c1[1] === a[1] && c2[0] === b[0] && c2[1] === b[1]);
    if (straight) {
      pts.push(b);
    } else {
      for (let sIdx = 1; sIdx <= 14; sIdx++) {
        const t = sIdx / 14, mt = 1 - t;
        pts.push([
          mt ** 3 * a[0] + 3 * mt ** 2 * t * c1[0] + 3 * mt * t ** 2 * c2[0] + t ** 3 * b[0],
          mt ** 3 * a[1] + 3 * mt ** 2 * t * c1[1] + 3 * mt * t ** 2 * c2[1] + t ** 3 * b[1],
        ]);
      }
    }
  }
  return [v[0], ...pts];
}

/** Аффинное перемножение [a,b,c,d,e,f] (row-major, как canvas). */
function mulM(m, n) {
  return [
    m[0] * n[0] + m[2] * n[1],
    m[1] * n[0] + m[3] * n[1],
    m[0] * n[2] + m[2] * n[3],
    m[1] * n[2] + m[3] * n[3],
    m[0] * n[4] + m[2] * n[5] + m[4],
    m[1] * n[4] + m[3] * n[5] + m[5],
  ];
}
const trM = (p, a, s, r) => {
  const rad = (r * Math.PI) / 180, cos = Math.cos(rad), sin = Math.sin(rad);
  const sx = s[0] / 100, sy = s.length > 1 ? s[1] / 100 : sx;
  return mulM(
    mulM(mulM([1, 0, 0, 1, p[0], p[1]], [cos, sin, -sin, cos, 0, 0]), [sx, 0, 0, sy, 0, 0]),
    [1, 0, 0, 1, -a[0], -a[1]],
  );
};
const applyM = (m, pt) => [m[0] * pt[0] + m[2] * pt[1] + m[4], m[1] * pt[0] + m[3] * pt[1] + m[5]];

/**
 * Рендер кадра композиции: слои снизу вверх, shape-слои с группами.
 * Возвращает RGBA-буфер (прозрачный фон).
 */
function renderFrame(comp, frame, size) {
  const canvas = Buffer.alloc(size * size * 4);
  const alphaBuf = new Float32Array(size * size);
  const scale = size / comp.w;
  const S = 2; // суперсэмплинг
  const SS = size * S;

  const paintPoly = (poly, matrix, { fillC, strokeC, strokeW }, opacity) => {
    const pts = poly.map((pt) => applyM(matrix, pt)).map(([x, y]) => [x * scale * S, y * scale * S]);
    const w = strokeC ? strokeW * Math.sqrt(Math.abs(matrix[0] * matrix[3] - matrix[1] * matrix[2])) * scale * S : 0;

    const draw = (isStroke) => {
      const layer = new Float32Array(SS * SS);
      if (isStroke) {
        const r = w / 2;
        for (let k = 0; k < pts.length; k++) {
          const [x1, y1] = pts[k], [x2, y2] = pts[(k + 1) % pts.length];
          const dx = x2 - x1, dy = y2 - y1;
          const len2 = dx * dx + dy * dy || 1;
          const minX = Math.max(0, Math.floor(Math.min(x1, x2) - r - 1));
          const maxX = Math.min(SS - 1, Math.ceil(Math.max(x1, x2) + r + 1));
          const minY = Math.max(0, Math.floor(Math.min(y1, y2) - r - 1));
          const maxY = Math.min(SS - 1, Math.ceil(Math.max(y1, y2) + r + 1));
          for (let py = minY; py <= maxY; py++) {
            for (let px = minX; px <= maxX; px++) {
              const xc = px + 0.5, yc = py + 0.5;
              let t = ((xc - x1) * dx + (yc - y1) * dy) / len2;
              t = Math.max(0, Math.min(1, t));
              const qx = x1 + t * dx, qy = y1 + t * dy;
              if ((xc - qx) ** 2 + (yc - qy) ** 2 <= r * r) layer[py * SS + px] = 1;
            }
          }
        }
      } else {
        for (let py = 0; py < SS; py++) {
          const yc = py + 0.5;
          const xs = [];
          for (let k = 0; k < pts.length; k++) {
            const [x1, y1] = pts[k], [x2, y2] = pts[(k + 1) % pts.length];
            if ((y1 <= yc && y2 > yc) || (y2 <= yc && y1 > yc)) {
              xs.push(x1 + ((yc - y1) * (x2 - x1)) / (y2 - y1));
            }
          }
          xs.sort((p, q) => p - q);
          for (let j = 0; j + 1 < xs.length; j += 2) {
            const from = Math.max(0, Math.ceil(xs[j] - 0.5));
            const to = Math.min(SS - 1, Math.floor(xs[j + 1] - 0.5));
            for (let px = from; px <= to; px++) layer[py * SS + px] = 1;
          }
        }
      }
      // Даунсэмплинг ×S и наложение цвета.
      const rgb = (isStroke ? strokeC : fillC).map((c) => Math.round(c * 255));
      for (let y = 0; y < size; y++) {
        for (let x = 0; x < size; x++) {
          let sum = 0;
          for (let dy = 0; dy < S; dy++) {
            for (let dx = 0; dx < S; dx++) sum += layer[(y * S + dy) * SS + x * S + dx];
          }
          const a = (sum / (S * S)) * opacity;
          if (a <= 0.004) continue;
          const k = y * size + x;
          const dA = alphaBuf[k];
          const outA = a + dA * (1 - a);
          canvas[k * 4] = Math.round((rgb[0] * a + canvas[k * 4] * dA * (1 - a)) / outA);
          canvas[k * 4 + 1] = Math.round((rgb[1] * a + canvas[k * 4 + 1] * dA * (1 - a)) / outA);
          canvas[k * 4 + 2] = Math.round((rgb[2] * a + canvas[k * 4 + 2] * dA * (1 - a)) / outA);
          alphaBuf[k] = outA;
          canvas[k * 4 + 3] = Math.round(outA * 255);
        }
      }
    };
    if (fillC) draw(false);
    if (strokeC) draw(true);
  };

  const paintItems = (items, parentM, parentO) => {
    // transform группы замыкает список items.
    const trIdx = items.findIndex((it) => it.ty === "tr");
    if (trIdx === -1) return;
    const tr = items[trIdx];
    const p = propValue(tr.p, frame), a = propValue(tr.a, frame);
    const s = propValue(tr.s, frame), r = propValue(tr.r, frame);
    const o = (propValue(tr.o, frame)[0] / 100) * parentO;
    const m = mulM(parentM, trM(p, a, s, r[0]));
    // Краски группы применяются ко всем фигурам этой группы.
    const paints = items.filter((it) => it.ty === "fl" || it.ty === "st");
    if (paints.length === 0 && !items.some((it) => it.ty === "gr")) return;
    for (const it of items) {
      if (it.ty === "tr" || it.ty === "fl" || it.ty === "st") continue;
      if (it.ty === "gr") { paintItems(it.it, m, o); continue; }
      let poly = null;
      if (it.ty === "rc") {
        const [w, h] = propValue(it.s, frame);
        const cp = propValue(it.p, frame);
        poly = [[-w / 2, -h / 2], [w / 2, -h / 2], [w / 2, h / 2], [-w / 2, h / 2]].map(
          ([x, y]) => [x + cp[0], y + cp[1]],
        );
      } else if (it.ty === "el") {
        const [w, h] = propValue(it.s, frame);
        const cp = propValue(it.p, frame);
        poly = [];
        for (let k = 0; k < 28; k++) {
          const ang = (Math.PI * 2 * k) / 28;
          poly.push([cp[0] + Math.cos(ang) * w / 2, cp[1] + Math.sin(ang) * h / 2]);
        }
      } else if (it.ty === "sh") {
        poly = flattenLottiePath(it.ks.k ?? it.ks);
      }
      if (!poly) continue;
      for (const paint of paints) {
        const fillC = paint.ty === "fl" ? paint.c.k.slice(0, 3) : null;
        const strokeC = paint.ty === "st" ? paint.c.k.slice(0, 3) : null;
        const op = ((paint.o?.k ?? 100) / 100) * o;
        const sw = paint.ty === "st" ? paint.w.k : 0;
        paintPoly(poly, m, { fillC, strokeC, strokeW: sw }, op);
      }
    }
  };

  for (const layer of [...comp.layers].reverse()) {
    if (frame < layer.ip || frame > layer.op) continue;
    const p = propValue(layer.ks.p, frame), a = propValue(layer.ks.a, frame);
    const s = propValue(layer.ks.s, frame), r = propValue(layer.ks.r, frame);
    const o = propValue(layer.ks.o, frame)[0] / 100;
    if (o <= 0.004) continue;
    const m = trM(p, a, s, r[0]);
    // Слой содержит группы фигур (transform живёт внутри каждой группы).
    for (const item of layer.shapes) {
      if (item.ty === "gr") paintItems(item.it, m, o);
    }
  }
  return canvas;
}

// CRC32 (как в preview-menu-icons.mjs).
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
function pngChunk(type, data) {
  const len = Buffer.alloc(4);
  len.writeUInt32BE(data.length);
  const body = Buffer.concat([Buffer.from(type, "ascii"), data]);
  const crc = Buffer.alloc(4);
  crc.writeUInt32BE(crc32(body));
  return Buffer.concat([len, body, crc]);
}
function writePng(file, width, height, rgba) {
  const ihdr = Buffer.alloc(13);
  ihdr.writeUInt32BE(width, 0);
  ihdr.writeUInt32BE(height, 4);
  ihdr[8] = 8;
  ihdr[9] = 6;
  const raw = Buffer.alloc(height * (width * 4 + 1));
  for (let y = 0; y < height; y++) {
    raw[y * (width * 4 + 1)] = 0;
    rgba.copy(raw, y * (width * 4 + 1) + 1, y * width * 4, (y + 1) * width * 4);
  }
  const png = Buffer.concat([
    Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]),
    pngChunk("IHDR", ihdr),
    pngChunk("IDAT", zlib.deflateSync(raw, { level: 9 })),
    pngChunk("IEND", Buffer.alloc(0)),
  ]);
  fs.writeFileSync(file, png);
}

/** Лента кадров: сетка ячеек с бумажным фоном. */
function filmstrip(comp, frames, outFile, cell = 190) {
  const pad = 6;
  const cols = Math.min(4, frames.length);
  const rows = Math.ceil(frames.length / cols);
  const W = pad + cols * (cell + pad);
  const H = pad + rows * (cell + pad);
  const scene = Buffer.alloc(W * H * 4);
  for (let k = 0; k < W * H; k++) {
    scene[k * 4] = 0xf6; scene[k * 4 + 1] = 0xf1; scene[k * 4 + 2] = 0xe5; scene[k * 4 + 3] = 255;
  }
  frames.forEach((f, idx) => {
    const frame = renderFrame(comp, f, cell);
    let maxA = 0;
    for (let k = 0; k < cell * cell; k++) maxA = Math.max(maxA, frame[k * 4 + 3]);
    console.log(`  frame ${f}: maxAlpha=${maxA}`);
    const ox = pad + (idx % cols) * (cell + pad);
    const oy = pad + Math.floor(idx / cols) * (cell + pad);
    for (let y = 0; y < cell; y++) {
      for (let x = 0; x < cell; x++) {
        const s = (y * cell + x) * 4;
        const a = frame[s + 3] / 255;
        const d = ((oy + y) * W + ox + x) * 4;
        scene[d] = Math.round(frame[s] * a + scene[d] * (1 - a));
        scene[d + 1] = Math.round(frame[s + 1] * a + scene[d + 1] * (1 - a));
        scene[d + 2] = Math.round(frame[s + 2] * a + scene[d + 2] * (1 - a));
      }
    }
  });
  fs.mkdirSync(path.dirname(outFile), { recursive: true });
  writePng(outFile, W, H, scene);
  console.log("OK", outFile);
}

function renderPreviews(E) {
  const builders = buildersFor(E);
  filmstrip(
    builders.confetti(E),
    [2, 16, 30, 44, 58, 72, 86, 100, 114, 126],
    path.join(E.previewDir, "confetti.png"),
  );
  filmstrip(
    builders.celebration(E),
    [4, 10, 16, 22, 30, 40, 52, 66, 84, 98],
    path.join(E.previewDir, "celebration.png"),
  );
  filmstrip(
    builders.loading(E),
    [0, 11, 22, 34, 45, 56, 67, 79],
    path.join(E.previewDir, "loading.png"),
  );
}

// ── Исполнение: рендерер объявлен выше, можно писать и превьюшки ──

for (const name of names) {
  const E = EDITIONS[name];
  if (!E) {
    console.error(`Неизвестное издание: ${name} (доступны: ${Object.keys(EDITIONS).join(", ")})`);
    process.exit(1);
  }
  fs.mkdirSync(E.outDir, { recursive: true });
  for (const { name: file, json } of BUILDS(E)) {
    const out = path.join(E.outDir, `${file}.json`);
    fs.writeFileSync(out, JSON.stringify(json));
    const kb = (fs.statSync(out).size / 1024).toFixed(1);
    console.log("OK", out, `${kb} KB`);
  }
  renderPreviews(E);
}
