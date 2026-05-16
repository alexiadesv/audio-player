"""Flask app: single-page audio player with static assets and downloadable tracks."""

from __future__ import annotations

import os
from pathlib import Path

from flask import Flask, render_template, send_from_directory

BASE_DIR = Path(__file__).resolve().parent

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
        "next page.png",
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
    template_folder="templates",
    static_folder="static",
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
            {"id": 1, "disc": "cd3.png", "audio": "brushin my teethies.m4a"},
            {"id": 2, "disc": "cd13.png", "audio": "bathing for my date~.m4a"},
            {"id": 3, "disc": "cd14.png", "audio": "after the date 🤭.m4a"},
        ],
    )


@app.route("/page2")
def page_two():
    return render_template("page2.html", page=2)


@app.route("/page1_assets/<path:filename>")
def page1_assets(filename: str):
    return send_from_directory(BASE_DIR / "page1_assets", filename)


@app.route("/page2_assets/<path:filename>")
def page2_assets(filename: str):
    return send_from_directory(BASE_DIR / "page2_assets", filename)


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
