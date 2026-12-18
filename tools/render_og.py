#!/usr/bin/env python3
"""Рендерит OG-обложки 1200×630 из tools/og-company.html и tools/og-sineva.html.

Нужен установленный Chrome/Chromium/Edge и Pillow. Запуск:
    python tools/render_og.py

Временный локальный HTTP-сервер отдаёт папку сайта, headless-браузер делает
скриншот страницы 1200×630, затем PNG переводится в JPEG (quality 90).
"""
from __future__ import annotations

import functools
import http.server
import os
import shutil
import subprocess
import tempfile
import threading
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
TARGETS = [
    ("og-company.html", ROOT / "assets" / "brand" / "og-cover.jpg", "ZGames 1200×630"),
    ("og-sineva.html", ROOT / "sineva" / "assets" / "og-cover.jpg", "Синева 1200×630"),
]


def find_browser() -> str:
    candidates = [
        os.environ.get("CHROME_PATH", ""),
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        shutil.which("google-chrome") or "",
        shutil.which("chromium") or "",
    ]
    for candidate in candidates:
        if candidate and Path(candidate).is_file():
            return candidate
    raise SystemExit("Не найден Chrome/Chromium/Edge. Укажите путь в переменной CHROME_PATH.")


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, fmt, *args):  # noqa: D401 - тишина в консоли
        pass


def main() -> None:
    browser = find_browser()
    handler = functools.partial(QuietHandler, directory=str(ROOT))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        with tempfile.TemporaryDirectory(prefix="zgames_og_") as tmp:
            tmp_path = Path(tmp)
            for html_name, dst, label in TARGETS:
                png = tmp_path / (Path(html_name).stem + ".png")
                profile = tmp_path / ("profile-" + Path(html_name).stem)
                url = f"http://127.0.0.1:{port}/tools/{html_name}"
                cmd = [
                    browser,
                    "--headless=new",
                    "--disable-gpu",
                    "--hide-scrollbars",
                    "--no-first-run",
                    "--no-default-browser-check",
                    "--force-device-scale-factor=1",
                    "--window-size=1200,630",
                    "--virtual-time-budget=5000",
                    f"--user-data-dir={profile}",
                    f"--screenshot={png}",
                    url,
                ]
                subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                if not png.exists():
                    raise SystemExit(f"Браузер не создал скриншот: {png}")
                with Image.open(png) as im:
                    if im.size != (1200, 630):
                        raise SystemExit(f"{html_name}: ожидался размер 1200×630, получено {im.size}")
                    dst.parent.mkdir(parents=True, exist_ok=True)
                    im.convert("RGB").save(dst, "JPEG", quality=90, optimize=True, progressive=True)
                print(f"{label} → {dst.relative_to(ROOT)} ({dst.stat().st_size // 1024} KB)")
    finally:
        server.shutdown()
        server.server_close()


if __name__ == "__main__":
    main()
