# gadget-lab 🔧

A personal playground for poking at, understanding and improving **devices I own**.
This is separate from the Maji Safi and CFO-system work, and it's just for fun.

Ground rules:
- Only my own devices and accounts.
- Read first, then write. Back up before you flash anything.
- Firmware flashing can brick hardware, so do it last and on purpose.

---

## Project menu

Rough guide: 🟢 = an evening, 🟡 = a weekend, 🔴 = deep rabbit hole

### 🎧 Galaxy Buds (`galaxy-buds/`)
Galaxy Buds talk to the phone over a Bluetooth serial (RFCOMM/SPP) channel using a
protocol the community has reverse-engineered. The open-source
[GalaxyBudsClient](https://github.com/timschneeb/GalaxyBudsClient) project is the best reference.

| Idea | Level | What you get |
|---|---|---|
| Read battery, case and wear status from a laptop | 🟢 | `buds_status.py` starter, included |
| Packet sniffer: log every message the buds send | 🟢 | Learn the protocol by watching it |
| Custom touch actions (e.g. long-press launches a script on the PC) | 🟡 | Buds act as a remote control |
| Head-gesture control using the Buds Pro motion sensors (nod = yes, shake = no) | 🟡 | Hands-free control of music and slides |
| Low-battery alerts to your phone and Telegram | 🟢 | Never get caught with dead buds |
| Ear-time tracker: how many hours a day you wear them | 🟢 | A small personal stats dashboard |
| Hidden debug and self-test menus (via GalaxyBudsClient) | 🟡 | See sensor readings and hardware info |
| Firmware inspection, downgrade and upgrade | 🔴 | Risky. Read the GalaxyBudsClient docs first |

### 📱 Phone (Samsung / Android)
| Idea | Level | What you get |
|---|---|---|
| Developer options + ADB over Wi-Fi: control the phone from a laptop | 🟢 | Screenshots, app installs, scripted taps |
| `scrcpy`: mirror and control the phone screen on a PC | 🟢 | Works without root |
| Debloat with `adb shell pm uninstall --user 0 <pkg>` | 🟢 | Removes junk apps, reversible |
| Samsung **Modes & Routines** and **Good Lock** modules | 🟢 | Deep customisation without root |
| Tasker / MacroDroid automations (e.g. buds connect → open Spotify) | 🟡 | Phone reacts to context |
| Termux: a real Linux shell on the phone, running Python scripts | 🟡 | Run gadget-lab scripts from your pocket |
| Read phone sensors (GPS, accelerometer) into your own app or dashboard | 🟡 | DIY fitness and location logging |
| Root / custom ROM | 🔴 | Trips Knox (permanent) and breaks Samsung Pay and Secure Folder. Only on a spare phone |

### 🏠 Home and other devices
| Idea | Level | What you get |
|---|---|---|
| Home Assistant on an old laptop or Raspberry Pi | 🟡 | One dashboard for every device |
| Smart TV control over the LAN (Samsung TVs have a local API) | 🟢 | Turn TV on/off from scripts |
| Wi-Fi router: see who's connected, block ads with Pi-hole | 🟡 | Faster, cleaner home network |
| ESP32 sensors ($5 boards): water tank level, temperature, door alarm | 🟡 | Real hardware hacking, cheap |
| Bluetooth LE scanner: see what devices are broadcasting around you | 🟢 | Learn how BLE works |
| Smartwatch / fitness band data export and analysis | 🟢 | Own your health data |
| Car OBD-II dongle (~$10): read engine data and fuel use | 🟡 | Live car dashboard on your phone |

> 💡 Possible bridge to Maji Safi: an ESP32 tank-level or flow sensor is the same skill
> as water-point monitoring. Keep it as a hobby here and take it to the business only if it proves useful.

---

## Setup (on your own computer, not the cloud)
Bluetooth needs real hardware, so these scripts run on your Linux laptop, Raspberry Pi or Termux.

```bash
pip install -r requirements.txt
```
