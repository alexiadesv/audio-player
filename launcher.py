"""Desktop launcher for the My Special Audios app.

Starts the Flask app via waitress on a free local port, opens the user's
default browser, and stays alive until the user closes the console.
"""

from __future__ import annotations

import logging
import socket
import sys
import threading
import time
import webbrowser

from waitress import serve

from app import app

logging.getLogger("waitress").setLevel(logging.ERROR)


def _pick_free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def _wait_for_server(port: int, timeout: float = 10.0) -> bool:
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            with socket.create_connection(("127.0.0.1", port), timeout=0.5):
                return True
        except OSError:
            time.sleep(0.1)
    return False


def main() -> int:
    port = _pick_free_port()
    url = f"http://127.0.0.1:{port}/"

    server_thread = threading.Thread(
        target=lambda: serve(app, host="127.0.0.1", port=port),
        daemon=True,
    )
    server_thread.start()

    if not _wait_for_server(port):
        print("Could not start the local server.", file=sys.stderr)
        return 1

    webbrowser.open(url)

    try:
        while server_thread.is_alive():
            time.sleep(0.5)
    except KeyboardInterrupt:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
