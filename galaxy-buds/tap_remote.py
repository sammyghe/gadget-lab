#!/usr/bin/env python3
"""
Buds Tap Remote: turn Galaxy Buds taps into PC shortcuts.

How it works: when the buds are connected to a PC, a tap sends a normal
"media key" (play/pause, next, previous). This script listens for those keys
and runs whatever you like. No hacking of the buds needed, and it works on any model.

Default Buds Core gestures -> media keys:
  single tap  -> play/pause
  double tap  -> next track
  triple tap  -> previous track
(Touch-and-hold is usually ANC/ambient and handled inside the buds, so the PC never sees it.)

Setup (Windows/macOS/Linux):
  pip install pynput
  python tap_remote.py               # watch mode: shows what each tap sends
Then edit ACTIONS below.

Note: the media key still reaches your music player too. Use these taps while
music is paused, or pick actions that don't care (e.g. mute mic).
"""
import datetime
import subprocess
import time
import webbrowser


# ---- Edit me -------------------------------------------------------------
# Each value is a Python function. A few examples to start from:
def open_url(url):
    return lambda: webbrowser.open(url)

def run(*args):
    # e.g. run("notepad.exe") or run("python", "my_script.py")
    return lambda: subprocess.Popen(list(args))

def log_moment():
    # "Bookmark this moment": appends a timestamp to a notes file.
    with open("buds_moments.txt", "a", encoding="utf-8") as f:
        f.write(datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S") + "  * idea / moment\n")
    print("   saved a moment to buds_moments.txt")

ACTIONS = {
    "play_pause": log_moment,                           # single tap
    "next":       open_url("https://www.google.com"),   # double tap
    "previous":   None,                                 # triple tap: None = do nothing
}
# --------------------------------------------------------------------------

_last = {}


def on_tap(name):
    now = time.time()
    if now - _last.get(name, 0) < 0.3:  # ignore double-fires
        return
    _last[name] = now
    print(f"{datetime.datetime.now():%H:%M:%S}  tap -> {name}")
    action = ACTIONS.get(name)
    if action:
        try:
            action()
        except Exception as e:  # keep listening even if one action fails
            print("   action failed:", e)


if __name__ == "__main__":
    from pynput import keyboard

    KEYMAP = {
        keyboard.Key.media_play_pause: "play_pause",
        keyboard.Key.media_next: "next",
        keyboard.Key.media_previous: "previous",
    }

    def on_press(key):
        name = KEYMAP.get(key)
        if name:
            on_tap(name)

    print("Listening for Buds taps... (Ctrl+C to quit)")
    with keyboard.Listener(on_press=on_press) as listener:
        listener.join()
