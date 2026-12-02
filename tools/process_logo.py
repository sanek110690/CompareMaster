#!/usr/bin/env python3
"""Convert a user-supplied logo image into the Quiz app branding resources.

Input: any square-ish raster image Pillow can read. PNG/WebP with a
transparent background is strongly preferred: the monochrome launcher
silhouette is built from the alpha channel, so a JPG (no alpha) yields a
solid square.

Outputs (all 1024x1024 RGBA PNG, written to --outdir):
  ic_logo_firm.png           - splash logo (content ~88% of canvas)
  ic_main.png                - legacy splash background logo (same content)
  ic_logo_quiz.png           - onboarding page 1 icon (same content)
  ic_launcher_foreground.png - adaptive icon foreground (content ~62% of the
                               canvas: adaptive icons mask ~1/3 of the edges,
                               the safe zone is the central ~61%)
  ic_launcher_monochrome.png - white silhouette built from foreground alpha

Usage:
  python tools/process_logo.py path/to/logo.png
  python tools/process_logo.py path/to/logo.png --outdir app/src/main/res/drawable

The script only writes the four files; it never touches code or other resources.
"""

import argparse
import sys
from pathlib import Path

from PIL import Image

CANVAS = 1024
SPLASH_SCALE = 0.88
LAUNCHER_SCALE = 0.62  # adaptive icon safe zone ~61% of canvas


def load_square(path: Path) -> Image.Image:
    im = Image.open(path)
    im = im.convert("RGBA")
    # Trim fully transparent margins so the logo fills the canvas uniformly
    # regardless of how much padding the source file carries.
    bbox = im.getchannel("A").getbbox()
    if bbox:
        im = im.crop(bbox)
    side = max(im.size)
    canvas = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    canvas.paste(im, ((side - im.width) // 2, (side - im.height) // 2), im)
    return canvas


def scaled_content(src: Image.Image, frac: float) -> Image.Image:
    """Resize the square source so its larger side is frac*CANVAS and center it."""
    target = int(CANVAS * frac)
    w, h = src.size
    if w >= h:
        nw, nh = target, max(1, round(target * h / w))
    else:
        nw, nh = max(1, round(target * w / h)), target
    content = src.resize((nw, nh), Image.LANCZOS)
    out = Image.new("RGBA", (CANVAS, CANVAS), (0, 0, 0, 0))
    out.paste(content, ((CANVAS - nw) // 2, (CANVAS - nh) // 2), content)
    return out


def monochrome(foreground: Image.Image) -> Image.Image:
    """White silhouette: same alpha as the foreground, fully white where visible."""
    white = Image.new("RGBA", foreground.size, (255, 255, 255, 0))
    white.putalpha(foreground.getchannel("A"))
    return white


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Convert a logo image into the Quiz app branding resources."
    )
    ap.add_argument("input", type=Path, help="source image (PNG/WebP preferred)")
    ap.add_argument(
        "--outdir",
        type=Path,
        default=Path("app/src/main/res/drawable"),
        help="destination folder (default: app/src/main/res/drawable)",
    )
    args = ap.parse_args()

    src = load_square(args.input)

    amin, amax = src.getchannel("A").getextrema()
    if amin == amax == 255:
        print("WARNING: input has no transparency - ic_launcher_monochrome.png")
        print("         will be a solid square. Prefer PNG/WebP with a transparent background.")

    splash = scaled_content(src, SPLASH_SCALE)
    foreground = scaled_content(src, LAUNCHER_SCALE)
    mono = monochrome(foreground)

    args.outdir.mkdir(parents=True, exist_ok=True)
    outputs = {
        "ic_logo_firm.png": splash,
        "ic_main.png": splash,
        "ic_logo_quiz.png": splash,
        "ic_launcher_foreground.png": foreground,
        "ic_launcher_monochrome.png": mono,
    }
    for name, im in outputs.items():
        p = args.outdir / name
        im.save(p, "PNG")
        print(f"wrote {p}  {im.size[0]}x{im.size[1]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
