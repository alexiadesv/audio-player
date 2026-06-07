"""Flask app: single-page audio player with static assets and downloadable tracks."""

from __future__ import annotations

import os
import sys
from pathlib import Path

from flask import Flask, render_template, send_from_directory

# When bundled by PyInstaller, assets are extracted to sys._MEIPASS at runtime.
# In dev/source mode, fall back to the directory containing this file.
BASE_DIR = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent))

# Filenames we recognize in page1_assets; any other .png is treated as the title banner export.
_PAGE1_KNOWN_PNG = frozenset(
    {
        "cd case1.png",
        "cd13.png",
        "cd14.png",
        "cd3.png",
        "homepage.png",
        "homepage_accent.png",
        "homepage_front.png",
        "pause button.png",
        "play button.png",
        "Press and Hold on a CD to Listen.png",
        "save button.png",
        "save icon.png",
    }
)


def _title_banner_filename() -> str | None:
    folder = BASE_DIR / "page1_assets"
    extra = [p.name for p in folder.glob("*.png") if p.name not in _PAGE1_KNOWN_PNG]
    if not extra:
        return None
    return extra[0]


app = Flask(
    __name__,
    template_folder=str(BASE_DIR / "templates"),
    static_folder=str(BASE_DIR / "static"),
    static_url_path="/static",
)


@app.context_processor
def _inject_page1_assets() -> dict:
    return {"title_banner": _title_banner_filename()}


@app.route("/")
@app.route("/page1")
def page_one():
    return render_template(
        "index.html",
        page=1,
        tracks=[
            {"id": 1, "disc": "cd3.png", "audio": "2tech-audio-presentation.mp3"},
            {"id": 2, "disc": "cd13.png", "audio": "fscm-productions-flowers.mp3"},
            {"id": 3, "disc": "cd14.png", "audio": "fsm-team-escp-downtown-walk.mp3"},
        ],
    )


@app.route("/page1_assets/<path:filename>")
def page1_assets(filename: str):
    return send_from_directory(BASE_DIR / "page1_assets", filename)


@app.route("/audio/<path:filename>")
def audio_download(filename: str):
    return send_from_directory(
        BASE_DIR / "static" / "audio",
        filename,
        as_attachment=True,
        download_name=filename,
    )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5000"))
    app.run(host="127.0.0.1", port=port, debug=True)
