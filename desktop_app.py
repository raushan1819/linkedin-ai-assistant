
import sys
import time
import subprocess
from pathlib import Path

import requests
import webview

BASE_DIR = Path(__file__).resolve().parent

PORT = 8502
APP_URL = f"http://127.0.0.1:{PORT}"

server = subprocess.Popen(
    [
        sys.executable,
        "-m",
        "streamlit",
        "run",
        str(BASE_DIR / "app.py"),
        "--server.headless=true",
        "--server.address=127.0.0.1",
        f"--server.port={PORT}"
    ],
    cwd=str(BASE_DIR)
)

try:
    print("Starting AI Assistant...")

    ready = False

    for _ in range(60):

        if server.poll() is not None:
            raise RuntimeError("Streamlit server stopped.")

        try:
            response = requests.get(
                APP_URL + "/_stcore/health",
                timeout=1
            )

            if response.status_code == 200:
                ready = True
                break

        except requests.RequestException:
            pass

        time.sleep(1)

    if not ready:
        raise RuntimeError("Server startup timed out.")

    webview.create_window(
        "LinkedIn AI Assistant V7.0",
        APP_URL,
        width=1400,
        height=900,
        min_size=(900, 600)
    )

    webview.start()

finally:
    if server.poll() is None:
        server.terminate()

        try:
            server.wait(timeout=5)
        except subprocess.TimeoutExpired:
            server.kill()
            server.wait()

    print("AI Assistant closed.")
