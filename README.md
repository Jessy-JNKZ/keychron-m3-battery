<div align="center">

<img src="images/Keychron-M3-Battery.png" alt="Keychron M3 Battery Monitor Logo" width="130" />

# Keychron M3 Battery Monitor

**Lightweight Windows system-tray telemetry & battery dashboard for the Keychron M3 wireless mouse.**

[![Release](https://img.shields.io/github/v/release/Jessy-JNKZ/keychron-m3-battery?color=00E676&label=Release&style=for-the-badge)](https://github.com/Jessy-JNKZ/keychron-m3-battery/releases/latest)
[![Platform](https://img.shields.io/badge/Platform-Windows%2010%20%2F%2011-29B6F6?style=for-the-badge&logo=windows)](https://github.com/Jessy-JNKZ/keychron-m3-battery)
[![Python](https://img.shields.io/badge/Built%20with-Python%203.11+-FF9800?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![License](https://img.shields.io/github/license/Jessy-JNKZ/keychron-m3-battery?color=71717A&style=for-the-badge)](LICENSE)

🌐 **English** | [🇫🇷 Français](README.fr.md)

[Download Latest Release](https://github.com/Jessy-JNKZ/keychron-m3-battery/releases/latest) • [Features](#-features) • [Screenshots](#-screenshots) • [Installation](#-installation) • [Build from Source](#-build-from-source)

</div>

---

## 📖 Overview

**Keychron M3 Battery Monitor** reads real-time battery level and charging status directly over USB HID (`0x3434` / `0xD030` wireless & `0xD033` wired) without requiring heavy background suites or browser-based configurators.

Designed with a sleek dark UI, it lives quietly in your Windows system tray, estimates remaining battery life from your actual discharge curve, filters out false-positive HID spikes, and updates itself directly from GitHub Releases.

---

## ✨ Features

* **Real-Time HID Polling** — Detects battery percentage (`1–100%`) and USB charging state automatically in both wireless and wired modes.
* **4 Customizable Tray Icon Styles** — Choose between *Clean circle*, *Solid circle*, *Horizontal battery*, *Vertical battery*, plus an automatic charging bolt indicator.
* **Custom Color Thresholds & Polling Rate** — Adjust high/low battery color thresholds and refresh intervals (`15s`, `30s`, `1 min`, `5 min`).
* **Interactive Battery Dashboard** — Built-in Matplotlib dark telemetry chart featuring:
  * Color-coded segments (**Green** normal discharge, **Blue** charging, **Orange** estimated jump).
  * Interactive hover tooltips, mouse-wheel zoom, click-and-drag panning, and `24h` / `7 days` / `All` filters.
  * **Clean (`Corriger`)** button to automatically detect and purge anomalous HID spikes/drops from history.
  * **Reset (`Réinitialiser`)** button to wipe historical cycles cleanly.
* **Smart Autonomy & Charge Tracking** — Calculates estimated remaining hours/minutes from your active discharge cycle and logs your last 100% full charge timestamp.
* **Smart Notifications & Auto-Start** — Alerts you at `15%` low battery and `100%` full charge, with one-click Windows startup toggle.
* **Bilingual Interface (`EN` / `FR`)** — Automatic Windows system language detection or manual switch.
* **Standalone `.exe` & One-Click Self-Updater** — Checks GitHub Releases, verifies binary integrity, elevates via UAC if installed in `Program Files`, and restarts seamlessly.

---

## 📸 Screenshots

### Telemetry Dashboard
<div align="center">
  <img src="images/Keychron-App-EN3.png" alt="Keychron M3 Battery Monitor Dashboard" width="620" />
</div>

### System Tray Menu & Live Status
| Tray Context Menu | Live Tray Icon & Tooltip |
| :---: | :---: |
| <img src="images/Keychron%20App%20EN1.png" alt="System Tray Menu" width="340" /> | <img src="images/Keychron%20App%20EN2.png" alt="System Tray Tooltip" width="340" /> |

---

## 🚀 Installation

### Option 1 — Windows Installer (Recommended)
1. Go to the [**Latest Release**](https://github.com/Jessy-JNKZ/keychron-m3-battery/releases/latest) page.
2. Download **`KeychronBatteryMonitor-Setup-1.5.0.exe`**.
3. Run the installer to deploy the app to `C:\Program Files\Keychron Battery Monitor` and launch it automatically.

### Option 2 — Standalone Portable `.exe`
1. Download **`KeychronBatteryMonitor.exe`** from the [**Latest Release**](https://github.com/Jessy-JNKZ/keychron-m3-battery/releases/latest).
2. Run it from any folder (all configuration, logs, and history are stored cleanly in `%APPDATA%\KeychronBatteryMonitorJJ`).

---

## 🛠️ Build from Source

### Prerequisites
* Windows 10 / 11
* Python 3.10+
* Optional: [Inno Setup 6](https://jrsoftware.org/isinfo.php) (to build the `Program Files` setup executable)

### Steps
```bash
# 1. Clone the repository
git clone https://github.com/Jessy-JNKZ/keychron-m3-battery.git
cd keychron-m3-battery

# 2. Install runtime & build dependencies
pip install hidapi Pillow pystray matplotlib pyinstaller

# 3. Build KeychronBatteryMonitor.exe and multi-size .ico
python build.py
```

The standalone executable will be generated in `dist/KeychronBatteryMonitor.exe`. To compile the Windows installer, open `installer.iss` in **Inno Setup** and click **Compile**.

---

## 📁 Data & Privacy

All telemetry data stays strictly local on your machine under `%APPDATA%\KeychronBatteryMonitorJJ`:
* `config.json` — User preferences (tray style, language, thresholds, polling interval)
* `history.json` — Rolling 5-cycle battery history
* `stats.json` — Last 100% full charge timestamp

Network access is used solely to check `api.github.com` for new releases.

---

## 👤 Author

Developed by **Jessy JONKISZ**
* GitHub: [@Jessy-JNKZ](https://github.com/Jessy-JNKZ)
* X (Twitter): [@JNKZJessy](https://x.com/JNKZJessy)
