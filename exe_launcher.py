
import subprocess
import sys
from pathlib import Path
import ctypes

if getattr(sys, "frozen", False):
    folder = Path(sys.executable).resolve().parent
else:
    folder = Path(__file__).resolve().parent

python = folder / ".venv" / "Scripts" / "pythonw.exe"
script = folder / "desktop_app.py"

try:
    if not python.exists() or not script.exists():
        raise FileNotFoundError(
            "Required application files are missing."
        )

    subprocess.Popen(
        [str(python), str(script)],
        cwd=str(folder),
        creationflags=subprocess.CREATE_NO_WINDOW
    )

except Exception as error:
    ctypes.windll.user32.MessageBoxW(
        None,
        str(error),
        "AI Assistant Error",
        16
    )
