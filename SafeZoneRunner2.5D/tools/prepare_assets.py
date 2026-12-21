#!/usr/bin/env python3
"""Prepare the optimized landing assets from the current game materials.

Sources (default layout on the author's machine):
  * D:\\IT\\Safe Zone Runner\\Preview\\RuStore-Ready-v2\\screenshots — 8 fresh 1080x1920 posters
  * C:\\Users\\Dmitriy\\RunnerSafeZone\\build\\rustore-v2\\captures — raw 1080x2340 phone captures
  * C:\\Users\\Dmitriy\\RunnerSafeZone\\Assets — UI fonts and key art
  * D:\\IT\\Safe Zone Runner\\landing\\assets\\heroes — six transparent hero portraits

Usage:
  python tools/prepare_assets.py [--landing DIR] [--screens DIR] [--captures DIR]
                                 [--assets DIR] [--heroes DIR]
The script rewrites only the web-ready files inside landing/assets.
"""
from __future__ import annotations

import argparse
import shutil
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps
from fontTools import subset
from fontTools.ttLib import TTFont

DEFAULT_LANDING = Path(r"D:\IT\Safe Zone Runner\landing")
DEFAULT_SCREENS = Path(r"D:\IT\Safe Zone Runner\Preview\RuStore-Ready-v2\screenshots")
DEFAULT_CAPTURES = Path(r"C:\Users\Dmitriy\RunnerSafeZone\build\rustore-v2\captures")
DEFAULT_ASSETS = Path(r"C:\Users\Dmitriy\RunnerSafeZone\Assets")
DEFAULT_HEROES = Path(r"C:\Users\Dmitriy\RunnerSafeZone\Assets\Sprites\Player\Characters\portrait")

POSTERS = {
    "01-main-menu": "01-main-menu.png",
    "02-game-modes": "02-game-modes.png",
    "03-run-and-dodge": "03-run-and-dodge.png",
    "04-collect-coins": "04-collect-coins.png",
    "05-choose-your-hero": "05-choose-your-hero.png",
    "06-upgrade-gear": "06-upgrade-gear.png",
    "07-upgrade-survivor": "07-upgrade-survivor.png",
    "08-shop": "08-shop.png",
}

RAW_SCREENS = {
    "menu": "inpaint2-after-back.png",
    "modes": "mode-select.png",
    "run": r"seq/seq-04.png",
    "heroes": "heroes.png",
    "gear": "gear2.png",
    "hangar": "inpaint2-hangar.png",
}

HERO_IDS = ["survivor", "medic", "military", "firefighter", "mechanic", "scout"]

# Transparent source icons from Assets/UI/Icons.
ICON_SOURCES = {
    "gear-medkit": "medkit.png",
    "gear-radio": "radio.png",
    "gear-flashlight": "flashlight.png",
    "gear-backpack": "backpack.png",
    "gear-armor": "armor.png",
    "gear-booster": "booster.png",
    "skill-speed": "speed.png",
    "skill-stamina": "stamina.png",
    "skill-health": "health.png",
    "skill-resistance": "resistance.png",
    "skill-reward": "reward.png",
    "ui-coin": "IconCoin.png",
    "ui-gem": "IconDiamond.png",
    "ui-heart": "IconHeart.png",
    "ui-pin": "IconPin.png",
    "ui-calendar": "Icon_daily.png",
    "ui-trophy": "Icon_achievements.png",
    "ui-shop": "pack_survivor.png",
}

EXTRA_ICON_SOURCES = {
    "ui-rescued": r"Sprites/UI/Results/icon_rescued.png",
    "ui-zombie": r"UI/Icons/ZombieIcon.png",
}

FONT_SOURCES = {
    "oswald-600.woff2": "Fonts/UI/Oswald/Oswald-SemiBold.ttf",
    "oswald-700.woff2": "Fonts/UI/Oswald/Oswald-Bold.ttf",
    "golos-500.woff2": "Fonts/UI/Golos Text/GolosText-Medium.ttf",
    "golos-600.woff2": "Fonts/UI/Golos Text/GolosText-SemiBold.ttf",
}


def save_webp(im: Image.Image, path: Path, quality: int = 86, method: int = 6) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    im.save(path, "WEBP", quality=quality, method=method)


def clean_edge_handle(im: Image.Image) -> Image.Image:
    """Remove the Samsung Edge panel handle from the left edge of a capture."""
    arr = np.asarray(im.convert("RGB"))[:, :, ::-1].copy()  # BGR for OpenCV
    mask = np.zeros(arr.shape[:2], np.uint8)
    mask[1375:1615, 2:38] = 255
    out = cv2.inpaint(arr, mask, 5, cv2.INPAINT_TELEA)
    return Image.fromarray(out[:, :, ::-1], "RGB")


def subset_font(src: Path, dst: Path) -> None:
    """Embed only Latin + Cyrillic subsets to keep the fonts small."""
    font = TTFont(str(src))
    options = subset.Options()
    options.layout_features = ["*"]
    options.name_IDs = ["*"]
    options.notdef_outline = True
    options.recalc_bounds = True
    options.recalc_timestamp = False
    options.drop_tables += ["DSIG"]
    subsetter = subset.Subsetter(options=options)
    unicodes = (
        list(range(0x0020, 0x007F))
        + [0x00A0, 0x00AB, 0x00BB, 0x00D7, 0x2010, 0x2011, 0x2012, 0x2013, 0x2014,
           0x2018, 0x2019, 0x201C, 0x201D, 0x2022, 0x2026, 0x2030, 0x2039, 0x203A,
           0x2116, 0x2190, 0x2191, 0x2192, 0x2193, 0x2212, 0x221E]
        + list(range(0x0400, 0x0500))
    )
    subsetter.populate(unicodes=unicodes)
    subsetter.subset(font)
    dst.parent.mkdir(parents=True, exist_ok=True)
    font.flavor = "woff2"
    font.save(str(dst))


def make_og_cover(landing: Path, font_sources: dict[str, Path], key_art: Path) -> None:
    """1200x630 social cover: key art on the right, title and facts on the left."""
    W, H = 1200, 630
    base = Image.new("RGB", (W, H), "#0a0807")
    art = Image.open(key_art).convert("RGB")
    # Crop the artwork above the lettering so only the runner and the burning city remain.
    art = art.crop((0, 0, art.width, 750))
    art = ImageOps.fit(art, (700, H), method=Image.Resampling.LANCZOS, centering=(0.53, 0.28))
    base.paste(art, (W - art.width, 0))

    # darken toward the left with an eased gradient
    grad = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gp = grad.load()
    for x in range(W):
        t = max(0.0, min(1.0, (x - 300) / 560))
        alpha = int(252 * (1 - t) ** 1.35)
        for y in range(H):
            gp[x, y] = (10, 8, 7, alpha)
    base = Image.alpha_composite(base.convert("RGBA"), grad)

    # bottom/top vignette
    v = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    vd = ImageDraw.Draw(v)
    for y in range(H):
        a = int(150 * max(0, (y - 430) / 200)) + int(120 * max(0, (70 - y) / 70))
        vd.line([(0, y), (W, y)], fill=(7, 6, 5, min(220, a)))
    base = Image.alpha_composite(base, v)

    # hazard stripe bars
    def hazard(draw: ImageDraw.ImageDraw, y0: int, y1: int) -> None:
        step = 26
        for x in range(-40, W + step, step):
            draw.polygon(
                [(x, y1), (x + 14, y1), (x + 14 + (y1 - y0), y0), (x + (y1 - y0), y0)],
                fill="#f1ad36",
            )

    hz_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    hd = ImageDraw.Draw(hz_layer)
    hazard(hd, 0, 12)
    hazard(hd, H - 12, H)
    base = Image.alpha_composite(base, hz_layer)

    d = ImageDraw.Draw(base)
    f_display = ImageFont.truetype(str(font_sources["oswald-700.woff2"]), 88)
    f_sub = ImageFont.truetype(str(font_sources["oswald-600.woff2"]), 30)
    f_body = ImageFont.truetype(str(font_sources["golos-600.woff2"]), 23)
    f_small = ImageFont.truetype(str(font_sources["oswald-600.woff2"]), 20)

    # kicker
    d.rectangle((64, 74, 72, 104), fill="#ff7b1c")
    d.text((88, 78), "ПОСТАПОКАЛИПТИЧЕСКИЙ 2.5D-РАННЕР", font=f_small, fill="#ffb45a")
    # title
    d.text((60, 124), "ТВОЙ ЗАБЕГ", font=f_display, fill="#f4ecdc", stroke_width=0)
    d.text((60, 219), "НАЧИНАЕТСЯ", font=f_display, fill="#ff7b1c", stroke_width=0)
    # rule
    d.line([(64, 354), (574, 354)], fill=(255, 170, 80, 100), width=1)
    d.text((64, 376), "Беги по разбитой дороге. Собирай монеты.", font=f_body, fill="#e2d6c5")
    d.text((64, 411), "Спасай выживших. Доберись до убежища.", font=f_body, fill="#e2d6c5")

    # pills
    x = 64
    for label in ["2 РЕЖИМА", "6 ГЕРОЕВ", "ПРОКАЧКА"]:
        box = d.textbbox((0, 0), label, font=f_small)
        w = box[2] - box[0] + 28
        d.rounded_rectangle((x, 474, x + w, 514), radius=4, outline="#70543a", width=1, fill="#17110c")
        d.text((x + 14, 482), label, font=f_small, fill="#ffcf80")
        x += w + 10

    # bottom fact
    d.text((64, 565), "ANDROID  ·  RUSTORE  ·  БЕСПЛАТНО", font=f_sub, fill="#f4ecdc")
    # right-bottom app icon
    icon = Image.open(landing / "assets" / "icon.png").convert("RGBA").resize((108, 108), Image.Resampling.LANCZOS)
    mask = Image.new("L", (108, 108), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, 107, 107), radius=22, fill=255)
    base.paste(icon, (W - 164, H - 154), mask)

    out = base.convert("RGB")
    out.save(landing / "assets" / "og-cover.jpg", quality=90, optimize=True, progressive=True)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--landing", type=Path, default=DEFAULT_LANDING)
    ap.add_argument("--screens", type=Path, default=DEFAULT_SCREENS)
    ap.add_argument("--captures", type=Path, default=DEFAULT_CAPTURES)
    ap.add_argument("--assets", type=Path, default=DEFAULT_ASSETS)
    ap.add_argument("--heroes", type=Path, default=DEFAULT_HEROES)
    args = ap.parse_args()

    landing = args.landing
    assets = landing / "assets"
    (assets / "screens" / "raw").mkdir(parents=True, exist_ok=True)
    (assets / "fonts").mkdir(parents=True, exist_ok=True)
    (assets / "heroes").mkdir(parents=True, exist_ok=True)
    (assets / "backdrops").mkdir(parents=True, exist_ok=True)
    (assets / "icons").mkdir(parents=True, exist_ok=True)

    # 1. fonts
    for name, rel in FONT_SOURCES.items():
        src = args.assets / rel
        dst = assets / "fonts" / name
        subset_font(src, dst)
        print("font ", name, dst.stat().st_size)

    # 2. new official posters -> lossy full-resolution WebP (9:16 is stored as-is)
    for slug, filename in POSTERS.items():
        src = args.screens / filename
        im = Image.open(src).convert("RGB")
        assert im.size == (1080, 1920), (src, im.size)
        dst = assets / "screens" / f"{slug}.webp"
        save_webp(im, dst, quality=87)
        print("poster", slug, dst.stat().st_size)

    # 3. clean full-screen captures -> 720x1560 WebP (6:13, real phone proportions)
    for slug, rel in RAW_SCREENS.items():
        src = args.captures / rel
        im = Image.open(src).convert("RGB")
        if slug in ("menu", "hangar"):
            clean = im  # already cleaned by the RuStore v2 generator
        else:
            clean = clean_edge_handle(im)
        out = clean.resize((720, 1560), Image.Resampling.LANCZOS)
        dst = assets / "screens" / "raw" / f"{slug}.webp"
        save_webp(out, dst, quality=86)
        print("raw   ", slug, dst.stat().st_size)

    # 4. transparent hero portraits (sources: Assets/Sprites/Player/Characters/portrait)
    for hero in HERO_IDS:
        src = args.heroes / f"{hero}_portrait.png"
        im = Image.open(src).convert("RGBA")
        dst = assets / "heroes" / f"{hero}.webp"
        save_webp(im, dst, quality=92)
        print("hero  ", hero, dst.stat().st_size)

    # 4b. transparent UI / item icons
    for slug, filename in ICON_SOURCES.items():
        src = args.assets / "UI" / "Icons" / filename
        im = Image.open(src).convert("RGBA")
        im.thumbnail((200, 200), Image.Resampling.LANCZOS)
        dst = assets / "icons" / f"{slug}.webp"
        save_webp(im, dst, quality=90)
        print("icon  ", slug, dst.stat().st_size)

    for slug, rel in EXTRA_ICON_SOURCES.items():
        src = args.assets / rel
        im = Image.open(src).convert("RGBA")
        im.thumbnail((200, 200), Image.Resampling.LANCZOS)
        dst = assets / "icons" / f"{slug}.webp"
        save_webp(im, dst, quality=90)
        print("icon  ", slug, dst.stat().st_size)

    # 4c. subtle paper/film noise tile
    rng = np.random.default_rng(20261216)
    noise = rng.normal(128, 34, (180, 180, 1)).clip(0, 255).astype(np.uint8)
    noise = np.repeat(noise, 3, axis=2)
    Image.fromarray(noise, "RGB").save(assets / "noise.png", optimize=True)

    # 5. icon set from the fresh RuStore v2 icon
    src_icon = landing.parent / "Preview" / "RuStore-Ready-v2" / "icon" / "icon-512x512.png"
    icon = Image.open(src_icon).convert("RGB")
    icon.resize((512, 512), Image.Resampling.LANCZOS).save(assets / "icon.png", optimize=True)
    icon.resize((192, 192), Image.Resampling.LANCZOS).save(assets / "icon-192.png", optimize=True)
    icon.resize((180, 180), Image.Resampling.LANCZOS).save(assets / "icon-180.png", optimize=True)
    icon.resize((64, 64), Image.Resampling.LANCZOS).save(assets / "favicon-64.png", optimize=True)
    icon.resize((32, 32), Image.Resampling.LANCZOS).save(assets / "favicon-32.png", optimize=True)
    icon.save(assets / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48), (64, 64)])

    # 6. key art
    key = Image.open(args.assets / "Sprites" / "AppIcon.png").convert("RGB")
    save_webp(key, assets / "key-art.webp", quality=84)
    # hero backdrop (top part of the key art without the lettering), aspect preserved
    hero_bg = key.crop((0, 0, key.width, 750))
    hero_bg = hero_bg.resize((1600, round(1600 * hero_bg.height / hero_bg.width)), Image.Resampling.LANCZOS)
    hero_bg.save(assets / "backdrops" / "hero-sky.jpg", quality=82, optimize=True)

    # 7. social cover
    font_sources = {name: args.assets / rel for name, rel in FONT_SOURCES.items()}
    make_og_cover(landing, font_sources, args.assets / "Sprites" / "AppIcon.png")
    print("og cover ready")

    total = sum(p.stat().st_size for p in assets.rglob("*") if p.is_file())
    print(f"assets total: {total/1024/1024:.2f} MB")


if __name__ == "__main__":
    main()
