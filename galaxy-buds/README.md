# Galaxy Buds lab

## My buds
| | |
|---|---|
| Model | **Galaxy Buds Core, SM-R410** (box: SM-R410NZKACIS, CIS-region import, black) |
| Firmware | Earbuds `R410XXU0AYI2`, case `QR410CYCA` |
| Manufactured | 2026-03-04 |
| Bought | Kampala, 170k UGX |
| Paired with | Galaxy Note 20 + my PC |
| Authenticity | Separate L/R/case serials in Galaxy Wearable match the box sticker ✅. To confirm fully: ANC on/off makes an audible difference, and an official firmware update installs. |

## Buds Core plan (easiest first)
1. 🟢 **Tap Remote on PC**: `tap_remote.py`. Taps become PC shortcuts (bookmark a moment, open an app, mute the mic). No protocol hacking needed.
2. 🟢 **Phone side, no code**: Galaxy Wearable → *Earbuds settings* → *Labs* and touch-control options. Then a Samsung **Modes & Routines** routine:
   *"When Buds Core connect → open Spotify / set volume 40% / turn on Do Not Disturb"*.
3. 🟡 **Check whether GalaxyBudsClient supports the Buds Core yet** (it's newer than most supported models).
   If it does, `buds_status.py` can be pointed at it for battery and wear data.
4. 🟡 **Wear-time stats** once battery and wear data can be read.

## Step 1: Talk to the buds (🟢)
1. Pair the buds with a Linux laptop or Raspberry Pi and unpair or disconnect them from your phone.
2. `python3 buds_status.py --scan` finds the MAC address.
3. `python3 buds_status.py <MAC> --services` lists the RFCOMM channels. Look for a Samsung / non-audio one.
4. `python3 buds_status.py <MAC> -c <channel>` starts the listener. Take a bud out, put it back, tap it, and watch the messages.

Write down which model you have (Buds, Buds+, Live, Pro, Buds2, Buds2 Pro, Buds FE, Buds3...).
The message layout differs between models.

## Step 2: Make it useful
- [ ] Log battery % to a CSV every minute and graph wear time per day
- [ ] Desktop notification when a bud drops below 15%
- [ ] Map a touch event to a laptop action (next slide, mute mic)
- [ ] Buds Pro and newer: stream motion-sensor data and detect nod/shake gestures

## Step 3: Deeper (read before doing)
- GalaxyBudsClient (Windows/Linux/macOS app) already gives: hidden settings,
  self-test, debug info, firmware flashing and downgrade. Use it as a reference implementation.
- Firmware changes can brick the buds. Don't do it on your only pair.

## Notes / findings
_(Add discoveries here as you go: message IDs, payload layouts, what each byte means.)_
