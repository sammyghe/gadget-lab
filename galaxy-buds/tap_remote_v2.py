#!/usr/bin/env python3
"""
Buds Tap Remote v2 (Windows): catches Bluetooth earbud taps directly.

Why v2: Windows usually sends earbud taps (Bluetooth "AVRCP" commands) to
whichever app is playing media, not as keyboard presses. So this version plays
SILENCE on a loop, which makes it the active media app and lets it receive the taps.

Notes:
- If you start music in another app (YouTube, Spotify), that app becomes the
  active one and gets the taps instead. Restart this script to take them back.
- Actions are shared with tap_remote.py: edit ACTIONS there.
"""
import os
import struct
import tempfile
import time
import wave

from winrt.windows.foundation import Uri
from winrt.windows.media import (
    MediaPlaybackStatus,
    MediaPlaybackType,
    SystemMediaTransportControlsButton as Btn,
)
from winrt.windows.media.core import MediaSource
from winrt.windows.media.playback import MediaPlayer

from tap_remote import ACTIONS, on_tap


def make_silence(seconds=10):
    path = os.path.join(tempfile.gettempdir(), "buds_remote_silence.wav")
    if not os.path.exists(path):
        with wave.open(path, "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(8000)
            w.writeframes(struct.pack("<h", 0) * 8000 * seconds)
    return path


BUTTONS = {
    Btn.PLAY: "play_pause",
    Btn.PAUSE: "play_pause",
    Btn.NEXT: "next",
    Btn.PREVIOUS: "previous",
}


def main():
    player = MediaPlayer()
    player.command_manager.is_enabled = False  # we handle the buttons ourselves
    smtc = player.system_media_transport_controls
    smtc.is_enabled = True
    smtc.is_play_enabled = smtc.is_pause_enabled = True
    smtc.is_next_enabled = smtc.is_previous_enabled = True

    upd = smtc.display_updater
    upd.type = MediaPlaybackType.MUSIC
    upd.music_properties.title = "Buds Tap Remote"
    upd.music_properties.artist = "gadget-lab"
    upd.update()

    def on_button(sender, args):
        name = BUTTONS.get(args.button)
        if name:
            on_tap(name)
        smtc.playback_status = MediaPlaybackStatus.PLAYING  # stay the active app

    smtc.add_button_pressed(on_button)

    silence = make_silence()
    player.source = MediaSource.create_from_uri(Uri("file:///" + silence.replace("\\", "/")))
    player.is_looping_enabled = True
    player.play()
    smtc.playback_status = MediaPlaybackStatus.PLAYING

    print("Listening for Buds taps (v2)... close this window to stop.")
    print("Tip: you should see 'Buds Tap Remote' in the Windows volume / media popup.")
    while True:
        time.sleep(1)


if __name__ == "__main__":
    main()
