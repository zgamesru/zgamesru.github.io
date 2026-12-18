#!/usr/bin/env python3
"""Собирает оптимизированные ассеты сайта ZGames и заглушки «Синева».

Запуск из корня репозитория:
    python tools/prepare_assets.py

Исходники:
  * логотипы ZGames — D:/IT/ZGames/Logo (или D:/IT/ZGames/Лого)
  * материалы Safe Zone Runner — D:/IT/Safe Zone Runner/landing/assets
  * кадры «Синевы» — D:/IT/ZGames/source_assets/sineva (копии из репозитория игры)

Скрипт не растягивает изображения: для обложек/кадров сохраняются исходные
пропорции, для иконок используется квадратная обрезка по центру.
"""
from __future__ import annotations

import shutil
from pathlib import Path

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SZ = Path(r"D:\IT\Safe Zone Runner\landing\assets")
SINEVA = Path(r"D:\IT\ZGames\source_assets\sineva")
LOGOS = next(
    (p for p in (ROOT.parent / "Logo", ROOT.parent / "Лого") if p.is_dir()),
    ROOT.parent / "Logo",
)

BRAND = ROOT / "assets" / "brand"
SAFE = ROOT / "assets" / "safezone"
SIN_ROOT = ROOT / "assets" / "sineva"
SIN = ROOT / "sineva" / "assets"


def ensure_dirs() -> None:
    for d in (BRAND, SAFE, SIN_ROOT, SIN / "screens"):
        d.mkdir(parents=True, exist_ok=True)


def save_webp(im: Image.Image, dst: Path, quality: int = 86) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    im = im.convert("RGB")
    im.save(dst, "WEBP", quality=quality, method=6)
    print(f"{dst.relative_to(ROOT)}: {im.width}x{im.height}, {dst.stat().st_size // 1024} KB")


def resize_width(src: Path, dst: Path, width: int, quality: int = 86) -> None:
    with Image.open(src) as im:
        h = round(im.height * width / im.width)
        out = im.resize((width, h), Image.Resampling.LANCZOS)
        save_webp(out, dst, quality)


def square_icon(src: Path, size: int, dst: Path) -> None:
    with Image.open(src) as im:
        out = ImageOps.fit(im.convert("RGB"), (size, size), method=Image.Resampling.LANCZOS, centering=(0.5, 0.5))
        out.save(dst, "PNG", optimize=True)
        print(f"{dst.relative_to(ROOT)}: {size}x{size}, {dst.stat().st_size // 1024} KB")


def make_ico(src: Path, dst: Path) -> None:
    with Image.open(src) as im:
        im = im.convert("RGB")
        im.save(dst, format="ICO", sizes=[(16, 16), (32, 32), (48, 48)])
        print(f"{dst.relative_to(ROOT)}: ico {dst.stat().st_size // 1024} KB")


def main() -> None:
    ensure_dirs()

    # --- ZGames: единый логотип «Игровой мир в круге» (много миров) ---
    # Используется везде: шапка, подвал, документы, 404, иконки, манифест, OG,
    # а также знак студии на странице «Синевы». Металлическая эмблема в архив.
    world_src = LOGOS / "Логотип Z Games_ игровой мир в круге-1.png"

    with Image.open(world_src) as im:
        save_webp(im.resize((80, round(im.height * 80 / im.width)), Image.Resampling.LANCZOS), BRAND / "emblem-80.webp", 88)
        save_webp(im.resize((680, round(im.height * 680 / im.width)), Image.Resampling.LANCZOS), BRAND / "emblem.webp", 88)
    with Image.open(world_src) as im:
        save_webp(im.resize((760, round(im.height * 760 / im.width)), Image.Resampling.LANCZOS), BRAND / "gameworld.webp", 86)
    # Тот же знак нужен на автономной странице «Синевы» (шапка и футер).
    SIN.mkdir(parents=True, exist_ok=True)
    shutil.copy2(BRAND / "emblem-80.webp", SIN / "zgames-mark.webp")

    # Квадратные иконки из эмблемы (небольшая центральная обрезка, без искажений).
    square_icon(world_src, 512, BRAND / "icon-512.png")
    square_icon(world_src, 192, BRAND / "icon-192.png")
    square_icon(world_src, 180, BRAND / "apple-touch-icon.png")
    square_icon(world_src, 32, BRAND / "favicon-32.png")
    make_ico(BRAND / "icon-192.png", BRAND / "favicon.ico")

    # --- Safe Zone Runner: обложка, широкий герой, иконка ---
    resize_width(SZ / "key-art.webp", SAFE / "cover.webp", 760, 86)
    resize_width(SZ / "backdrops" / "hero-sky.jpg", SAFE / "hero.webp", 1400, 84)
    resize_width(SZ / "icon.png", SAFE / "icon.webp", 180, 88)

    # --- Синева: обложка, скрытые кадры (на будущее), иконки ---
    resize_width(SINEVA / "cover.png", SIN / "cover.webp", 1000, 86)
    resize_width(SINEVA / "cover.png", SIN_ROOT / "cover.webp", 1000, 86)
    resize_width(SINEVA / "pond-lanterns.png", SIN / "screens" / "pond-lanterns.webp", 1280, 88)
    resize_width(SINEVA / "homeground.png", SIN / "screens" / "homeground.webp", 1280, 88)
    resize_width(SINEVA / "finale.png", SIN / "screens" / "finale.webp", 1280, 86)
    resize_width(SINEVA / "kitchen.png", SIN / "screens" / "kitchen.webp", 640, 88)
    resize_width(SINEVA / "interior-ui.png", SIN / "screens" / "interior-ui.webp", 601, 88)
    resize_width(SINEVA / "pond-ui.png", SIN / "screens" / "pond-ui.webp", 601, 88)

    square_icon(SINEVA / "cover.png", 512, SIN / "icon-512.png")
    square_icon(SINEVA / "cover.png", 192, SIN / "icon-192.png")
    square_icon(SINEVA / "cover.png", 180, SIN / "apple-touch-icon.png")
    square_icon(SINEVA / "cover.png", 32, SIN / "favicon-32.png")
    make_ico(SIN / "icon-192.png", SIN / "favicon.ico")

    # Шумовая текстура (лёгкое зерно) для атмосферы «Синевы».
    shutil.copy2(SZ / "noise.png", SIN / "noise.png")
    print("noise copied; done")


if __name__ == "__main__":
    main()
