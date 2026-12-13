#!/usr/bin/env python3
"""
Prepare launcher visual assets for Attack on Titan 3 (PC) Indonesian Patcher.
Generates:
  - assets/bg_aot3_opt.webp (1280x763 high-DPI cover WebP)
  - assets/aot3_icon.ico (multi-res 16, 24, 32, 48, 64, 128, 256 px)
  - assets/aot3_icon_64.png
  - assets/aot3_icon_256.png
"""

import pathlib
from PIL import Image, ImageOps

WS_DIR = pathlib.Path(__file__).resolve().parent.parent
ASSETS_DIR = WS_DIR / "assets"


def main():
    bg_src = ASSETS_DIR / "bg_aot3.jpg"
    icon_src = ASSETS_DIR / "icon_aot3.jpg"
    if not bg_src.is_file():
        raise FileNotFoundError(f"Missing {bg_src}")
    if not icon_src.is_file():
        raise FileNotFoundError(f"Missing {icon_src}")

    with Image.open(bg_src) as im:
        print(f"[SRC] bg_aot3.jpg: {im.size} {im.mode}")
        bg_rgb = im.convert("RGB")
        # Keep natural aspect ratio up to 1440px wide for crisp Retina/HiDPI display
        w, h = bg_rgb.size
        if w > 1440:
            nh = int(h * (1440 / w))
            bg_rgb = bg_rgb.resize((1440, nh), Image.Resampling.LANCZOS)
        bg_webp = ASSETS_DIR / "bg_aot3_opt.webp"
        bg_rgb.save(bg_webp, format="WEBP", quality=90, method=6)
        print(f"[OUT] {bg_webp}: {bg_rgb.size} ({bg_webp.stat().st_size} bytes)")

    with Image.open(icon_src) as im:
        print(f"[SRC] icon_aot3.jpg: {im.size} {im.mode}")
        sq = ImageOps.fit(im.convert("RGBA"), (512, 512), method=Image.Resampling.LANCZOS)

        ico_path = ASSETS_DIR / "aot3_icon.ico"
        sizes = [(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)]
        sq.save(ico_path, format="ICO", sizes=sizes)
        print(f"[OUT] {ico_path}: sizes={sizes} ({ico_path.stat().st_size} bytes)")

        p64 = ASSETS_DIR / "aot3_icon_64.png"
        sq.resize((64, 64), Image.Resampling.LANCZOS).save(p64, format="PNG", optimize=True)
        print(f"[OUT] {p64}: 64x64 ({p64.stat().st_size} bytes)")

        p256 = ASSETS_DIR / "aot3_icon_256.png"
        sq.resize((256, 256), Image.Resampling.LANCZOS).save(p256, format="PNG", optimize=True)
        print(f"[OUT] {p256}: 256x256 ({p256.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
