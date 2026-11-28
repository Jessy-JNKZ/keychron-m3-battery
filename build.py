import os
import sys
import subprocess
from PIL import Image

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PNG_SOURCE = os.path.join(BASE_DIR, "Keychron-M3-Battery.png")
ICO_TARGET = os.path.join(BASE_DIR, "Keychron-M3-Battery.ico")
MAIN_SCRIPT = os.path.join(BASE_DIR, "keychron_battery_jj.py")
EXE_NAME = "KeychronBatteryMonitor.exe"

def build_ico():
    if not os.path.exists(PNG_SOURCE):
        raise FileNotFoundError(f"Fichier introuvable : {PNG_SOURCE}")
    img = Image.open(PNG_SOURCE).convert("RGBA")
    img.save(
        ICO_TARGET,
        format="ICO",
        sizes=[(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)]
    )
    print(f"[OK] Icône multi-tailles générée : {ICO_TARGET}")

def build_exe():
    cmd = [
        sys.executable, "-m", "PyInstaller",
        "--noconfirm",
        "--onefile",
        "--windowed",
        "--clean",
        "--name", os.path.splitext(EXE_NAME)[0],
        "--icon", ICO_TARGET,
        "--add-data", f"{PNG_SOURCE};.",
        "--add-data", f"{ICO_TARGET};.",
        "--collect-all", "matplotlib",
        "--hidden-import", "hid",
        "--hidden-import", "PIL._tkinter_finder",
        "--hidden-import", "pystray._win32",
        MAIN_SCRIPT
    ]
    print("[INFO] Compilation PyInstaller en cours...")
    subprocess.run(cmd, check=True, cwd=BASE_DIR)
    print(f"[OK] Exécutable généré : {os.path.join(BASE_DIR, 'dist', EXE_NAME)}")

if __name__ == "__main__":
    build_ico()
    build_exe()