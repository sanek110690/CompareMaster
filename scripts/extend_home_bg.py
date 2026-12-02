"""Расширяет фон главного экрана по вертикали без потери композиции.

Проблема: исходник 1080x1920 (9:16), а экраны телефонов 9:19.5..9:21.
ContentScale.Crop добивает высоту масштабом и срезает бока вместе
с лаврами и медалью.

Решение: достраиваем полотно до 9:22 (1080x2640). Поля сверху и снизу
заполняются размытой копией самой картинки — она читается как столешница
в расфокусе и не дублирует детали (в отличие от зеркальных повторов).
Края книги мягко растворяются в подложке, чтобы не было резкого стыка.

Запуск: python scripts/extend_home_bg.py
"""

from pathlib import Path

from PIL import Image, ImageEnhance, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "app" / "src" / "main" / "res" / "drawable-nodpi" / "home_bg.png"

TARGET_RATIO = 9 / 22   # выше любого телефона — запас по вертикали
BLUR_RADIUS = 48        # расфокус подложки
FEATHER = 56            # мягкий переход краёв книги в подложку, px
BACKDROP_DARKEN = 0.72  # подложка темнее книги — «свет на книге»


def main() -> None:
    if not SRC.exists():
        print("no home_bg.png in drawable-nodpi — nothing to extend")
        return

    im = Image.open(SRC).convert("RGB")
    width, height = im.size

    target_h = round(width / TARGET_RATIO)
    top = max(0, (target_h - height) // 2)
    if top == 0:
        print("canvas already tall enough")
        return

    # ── 1. Заготовка: книга по центру, поля заполнены её отражениями ──
    canvas = Image.new("RGB", (width, target_h), (0, 0, 0))
    canvas.paste(im, (0, top))
    if top > 0:
        canvas.paste(im.crop((0, 0, width, top)).transpose(Image.FLIP_TOP_BOTTOM), (0, 0))
    below = target_h - top - height
    if below > 0:
        strip = im.crop((0, height - below, width, height)).transpose(Image.FLIP_TOP_BOTTOM)
        canvas.paste(strip, (0, top + height))

    # ── 2. Подложка: та же картина, но расфокусированная и притемнённая ──
    backdrop = canvas.filter(ImageFilter.GaussianBlur(BLUR_RADIUS))
    backdrop = ImageEnhance.Brightness(backdrop).enhance(BACKDROP_DARKEN)
    backdrop = ImageEnhance.Color(backdrop).enhance(1.05)

    # ── 3. Книга поверх подложки, с растворением верхнего и нижнего края ──
    mask = Image.new("L", im.size, 255)
    mask_px = mask.load()
    im_small = im.load()
    for y in range(FEATHER):
        alpha = int(255 * (y / FEATHER) ** 0.85)
        for x in range(width):
            mask_px[x, y] = alpha
    for y in range(FEATHER):
        alpha = int(255 * (y / FEATHER) ** 0.85)
        for x in range(width):
            mask_px[x, im.size[1] - 1 - y] = alpha

    backdrop.paste(im, (0, top), mask)

    # ── 4. Виньетка: дерево уходит в тень к краям экрана ──
    shade = Image.new("L", (1, target_h))
    fade = target_h // 5
    for y in range(target_h):
        if y < fade:
            shade.putpixel((0, y), int(255 * (1 - y / fade) * 0.30))
        elif y > target_h - fade:
            shade.putpixel((0, y), int(255 * ((y - (target_h - fade)) / fade) * 0.26))
        else:
            shade.putpixel((0, y), 0)
    black = Image.new("RGB", backdrop.size, (16, 9, 7))
    out = Image.composite(black, backdrop, shade.resize(backdrop.size))

    out.save(SRC, format="PNG", optimize=True)
    print(f"ok: {width}x{target_h} (was {width}x{height})")


if __name__ == "__main__":
    main()
