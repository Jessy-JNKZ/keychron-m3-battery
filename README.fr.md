<div align="center">

<img src="images/Keychron-M3-Battery.png" alt="Logo Keychron M3 Battery Monitor" width="130" />

# Keychron M3 Battery Monitor

**Utilitaire Windows léger de télémétrie et suivi de batterie dans la zone de notification pour la souris sans fil Keychron M3.**

[![Release](https://img.shields.io/github/v/release/Jessy-JNKZ/keychron-m3-battery?color=00E676&label=Release&style=for-the-badge)](https://github.com/Jessy-JNKZ/keychron-m3-battery/releases/latest)
[![Plateforme](https://img.shields.io/badge/Plateforme-Windows%2010%20%2F%2011-29B6F6?style=for-the-badge&logo=windows)](https://github.com/Jessy-JNKZ/keychron-m3-battery)
[![Python](https://img.shields.io/badge/Développé%20avec-Python%203.11+-FF9800?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Licence](https://img.shields.io/github/license/Jessy-JNKZ/keychron-m3-battery?color=71717A&style=for-the-badge)](LICENSE)

[🌐 English](README.md) | 🇫🇷 **Français**

[Télécharger la dernière version](https://github.com/Jessy-JNKZ/keychron-m3-battery/releases/latest) • [Fonctionnalités](#-fonctionnalités) • [Aperçus](#-aperçus) • [Installation](#-installation) • [Compiler depuis les sources](#-compiler-depuis-les-sources)

</div>

---

## 📖 Présentation

**Keychron M3 Battery Monitor** lit en temps réel le niveau de batterie et l'état de charge directement via le protocole USB HID (`0x3434` / `0xD030` sans fil et `0xD033` filaire), sans nécessiter de logiciel constructeur lourd ni de configurateur web ouvert en arrière-plan.

Doté d'une interface sombre soignée, il se loge discrètement dans la barre système Windows, estime l'autonomie restante à partir de votre courbe réelle de décharge, filtre les faux positifs HID et se met à jour automatiquement depuis GitHub Releases.

---

## ✨ Fonctionnalités

* **Lecture HID en temps réel** — Détecte automatiquement le pourcentage de batterie (`1–100 %`) et la charge USB en mode sans fil comme filaire.
* **4 styles d'icônes dans le systray** — Choix entre *Cercle épuré*, *Cercle plein*, *Batterie horizontale*, *Batterie verticale*, ainsi qu'un éclair automatique pendant la charge.
* **Seuils de couleur et fréquence réglables** — Personnalisation des seuils orange/rouge et de l'intervalle de relevé (`15s`, `30s`, `1 min`, `5 min`).
* **Dashboard interactif de batterie** — Graphique sombre Matplotlib intégré avec :
  * Courbe colorée selon l'état (**Vert** décharge normale, **Bleu** en charge, **Orange** estimation / saut de %).
  * Infobulle dynamique au survol, zoom à la molette, déplacement au clic-glisser et filtres `24h` / `7 jours` / `Tout`.
  * Bouton **Corriger** pour détecter et purger automatiquement les relevés aberrants déjà enregistrés dans l'historique.
  * Bouton **Réinitialiser** pour remettre l'historique à zéro proprement.
* **Estimation d'autonomie et suivi de charge** — Calcule le temps restant estimé sur le cycle de décharge actif et mémorise la date de la dernière charge à 100 %.
* **Notifications et démarrage Windows** — Alertes à `15 %` (batterie faible) et `100 %` (charge complète), et activation du lancement au démarrage en un clic.
* **Interface bilingue (`FR` / `EN`)** — Détection automatique de la langue Windows ou sélection manuelle.
* **Exécutable `.exe` autonome & mise à jour automatique** — Vérifie les releases GitHub, contrôle l'intégrité du binaire, gère l'élévation UAC pour `Program Files` et redémarre automatiquement.

---

## 📸 Aperçus

### Dashboard de télémétrie
<div align="center">
  <img src="images/Keychron-App-FR3.png" alt="Dashboard Keychron M3 Battery Monitor" width="620" />
</div>

### Menu contextuel & infobulle de la zone de notification
| Menu du systray | Icône & estimation au survol |
| :---: | :---: |
| <img src="images/Keychron%20App%20FR1.png" alt="Menu zone de notification" width="340" /> | <img src="images/Keychron%20App%20FR2.png" alt="Infobulle zone de notification" width="340" /> |

---

## 🚀 Installation

### Option 1 — Installeur Windows (Recommandé)
1. Rendez-vous sur la page [**Latest Release**](https://github.com/Jessy-JNKZ/keychron-m3-battery/releases/latest).
2. Téléchargez **`KeychronBatteryMonitor-Setup-1.5.0.exe`**.
3. Lancez l'assistant pour installer l'application dans `C:\Program Files\Keychron Battery Monitor` et la démarrer automatiquement.

### Option 2 — Exécutable portable `.exe`
1. Téléchargez **`KeychronBatteryMonitor.exe`** depuis la [**Latest Release**](https://github.com/Jessy-JNKZ/keychron-m3-battery/releases/latest).
2. Exécutez-le depuis n'importe quel dossier (la configuration, les journaux et l'historique sont enregistrés dans `%APPDATA%\KeychronBatteryMonitorJJ`).

---

## 🛠️ Compiler depuis les sources

### Prérequis
* Windows 10 / 11
* Python 3.10+
* Optionnel : [Inno Setup 6](https://jrsoftware.org/isinfo.php) (pour générer l'installeur `Program Files`)

### Étapes
```bash
# 1. Cloner le dépôt
git clone https://github.com/Jessy-JNKZ/keychron-m3-battery.git
cd keychron-m3-battery

# 2. Installer les dépendances
pip install hidapi Pillow pystray matplotlib pyinstaller

# 3. Compiler KeychronBatteryMonitor.exe et l'icône .ico multi-tailles
python build.py
```

L'exécutable autonome est généré dans `dist/KeychronBatteryMonitor.exe`. Pour compiler l'installeur Windows, ouvrez `installer.iss` dans **Inno Setup** puis cliquez sur **Compile**.

---

## 📁 Données & Confidentialité

Toutes les données restent strictement locales sur votre PC dans `%APPDATA%\KeychronBatteryMonitorJJ` :
* `config.json` — Préférences utilisateur (style d'icône, langue, seuils, fréquence de relevé)
* `history.json` — Historique glissant des 5 derniers cycles de batterie
* `stats.json` — Horodatage de la dernière charge complète à 100 %

La seule requête réseau effectuée par l'application interroge `api.github.com` pour vérifier la disponibilité d'une mise à jour.

---

## 👤 Auteur

Développé par **Jessy JONKISZ**
* GitHub : [@Jessy-JNKZ](https://github.com/Jessy-JNKZ)
* X (Twitter) : [@JNKZJessy](https://x.com/JNKZJessy)
