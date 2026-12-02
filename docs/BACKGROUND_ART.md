# Фоновый арт главного экрана — «Книга рекордов»

Тема: **Book of Records** — светлый кремовый пергамент, королевский синий, золото.
Арт генерируется в ComfyUI локально и кладётся в `app/src/main/res/drawable-nodpi/`.

## Палитра (обязательные цвета в кадре)

| Роль | HEX |
|---|---|
| Фон / пергамент | `#FAF6EC` |
| Тёплый пергамент (тень) | `#F0E9D8` |
| Королевский синий | `#1E4E8C` |
| Тёмный синий | `#163A69` |
| Золото | `#D4A017` |
| Светлое золото | `#E8B84B` |
| Тёмно-синий текст | `#23324A` |

## Технические требования

- **Разрешение:** 1080 × 1920 (запас по краям) → после апскейла 1620 × 2400.
- **Aspect ratio:** 9:16 (ComfyUI: `1080x1920` или `896x1600` + upscale).
  Экраны телефонов выше — 9:19.5…9:21, поэтому 9:16 исходник достраивается
  скриптом (см. ниже).
- **Центр — пусто.** В центральной зоне (≈ 60% ширины × 55% высоты) НЕ должно быть
  деталей: там кнопка PLAY, иконка игры и боковые круглые кнопки. Только ровный светлый фон.
- **Декор — по краям:** углы и верхняя/нижняя полосы. Лавровые ветви в углах,
  ленты-медали, стрелки вверх/вниз, мелкие звёзды.
- **Контраст:** низкий. Арт не должен спорить с UI. Максимум `#EDE1C6` на светлом.
- **Стиль:** плоская иллюстрация с мягкими тенями, без фотореализма, без текста.
- **Прозрачность не нужна** — арт непрозрачный, но светлый.

## ComfyUI — позитивный промпт

```
top-down flat illustration of an open antique book of records on a warm cream
parchment table, soft golden laurel branches in the top-left and top-right
corners, small brass medals with ribbons hanging at the bottom corners,
subtle upward and downward arrows and tiny stars around the edges,
royal blue #1E4E8C and gold #D4A017 accents, cream background #FAF6EC,
large empty clean area in the center, very low contrast, minimal, elegant,
vector-like flat design with soft shadows, no text, no letters, no logos,
mobile game background, vertical composition
```

## ComfyUI — негативный промпт

```
text, letters, words, watermark, logo, signature, clutter in the center,
high contrast, dark background, photorealism, photo, 3d render, noisy,
grunge, scary, gothic, neon, saturated colors, busy pattern, blurry
```

## Параметры (SDXL / Juggernaut / DreamShaper)

- Steps: 28–35
- CFG: 5.0–6.5
- Sampler: DPM++ 2M Karras
- Seed: любой, главное — проверить, что центр пуст
- Denoise: 1.0 (txt2img)

## Что сделать после генерации

1. Проверить центр: наложить прямоугольник 60%×55% по центру — деталей быть не должно.
2. Положить файл как `res/drawable-nodpi/home_bg.png` (PNG, без альфы, 9:16).
3. **Обязательно** достроить полотно под экраны телефонов:

   ```powershell
   python scripts/extend_home_bg.py
   ```

   Скрипт доводит картинку до 9:22 (1080×2640): сверху и снизу добавляет
   размытую копию самой картинки — она читается как столешница в расфокусе.
   Без этого шага `ContentScale.Crop` увеличит картинку и срежет лавры и медаль.

4. В `HomeScreen` фон уже подключён: `Image(..., contentScale = ContentScale.Crop)`.
   `Crop` нужен именно из-за запаса 9:22 — на любом телефоне срежутся только
   размытые поля, книга останется целой.
5. Если контраст высокий — уменьшить `BACKDROP_DARKEN` в скрипте или притемнить
   фон оверлеем `AppBg.copy(alpha = 0.2f)`.

Скрипт идемпотентен: повторный запуск на уже расширенном файле ничего не делает.

## Варианты (если первый не зайдёт)

- **Запасной A:** светлый мраморный зал с колоннами по краям, весы в верхних углах.
- **Запасной B:** стилизованные рекордные таблички с цифрами по краям (без читаемого текста).
