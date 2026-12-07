# gadget-lab roadmap (what Sammy wants)

Agreed 2026-12-07. Works on **both** the Note 20 and the Windows PC.
Setup style: **one-time setup, then hands-off**. Claude runs and fixes things directly; no ZIP downloads.

## Phase 0: One-time setup (do once)
- [ ] Let Claude run on the PC (Remote Control or a local Claude Code session), so Claude installs, runs and fixes things itself
- [ ] Note 20: turn on Developer options + USB/Wi-Fi debugging, so Claude can reach the phone from the PC with `adb`

## Phase 1: Galaxy Buds Core 🎧 (current focus)
1. **Make them talk**
   - Phone: Galaxy Wearable → read notifications aloud (WhatsApp, SMS, calls) in the buds
   - PC: "Buds Assistant": tap → speak into the buds mic → AI answers in your ear (weather, notes, quick questions)
   - Spoken alerts: "Left bud 15%", "Meeting in 5 minutes"
2. **Better sound / ANC / battery**
   - Best EQ preset and ANC settings for Kampala streets, boda rides and calls
   - Battery-saving settings, plus a check of each bud's battery health over time
   - Firmware: stay on the latest official version (CIS units still update)
3. **Stats and alerts**
   - Battery log + low-battery alert on phone and PC
   - Daily wear time (hours in ear)
   - "Left the buds behind" alert when they disconnect far from the phone
4. **Understand how they work**
   - Sniff and decode the Bluetooth messages (`buds_status.py`), and document each byte in `galaxy-buds/README.md`

## Phase 2: Wi-Fi router 📶
- Update firmware safely, change Wi-Fi name/password, see who is connected, kick unknown devices
- Parental / ad blocking, speed checks, a script to restart the router
- Needs: router brand and model

## Phase 3: Phone tricks 📱
- Control the Note 20 from the PC (screen mirror, file drop, scripted taps)
- Remove bloatware, Samsung Good Lock, Modes & Routines

## Phase 4: Home / internet 🏠
- Pi-hole ad blocking, TV control, Home Assistant dashboard

## Phase 5: ESP32 sensors 🔌
- Water tank level sensor (possible Maji Safi crossover), temperature, door alarm
