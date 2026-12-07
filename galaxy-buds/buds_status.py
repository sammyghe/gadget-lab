#!/usr/bin/env python3
"""
Galaxy Buds status reader / packet sniffer (starter).

Connects to your paired Galaxy Buds over Bluetooth RFCOMM (serial), then reads
and decodes the messages they send. It only listens and sends nothing, so it is safe.

Protocol notes (from the community reverse-engineering in GalaxyBudsClient):
  frame = SOM | header(2 bytes, LE) | msg_id(1) | payload | crc16(2, LE) | EOM
  - Buds (2019):        SOM=0xFE  EOM=0xEE
  - Buds+ and newer:    SOM=0xFD  EOM=0xDD
  - header low 10 bits = length of (msg_id + payload + crc)
  - crc16 = CRC-16/XMODEM over msg_id + payload
Status payload field offsets differ by model and firmware. Check them against
GalaxyBudsClient's message decoders before trusting the decoded values.

Usage (on a Linux machine with Bluetooth, buds paired and out of the case):
  python3 buds_status.py --scan                 # find your buds' MAC address
  python3 buds_status.py AA:BB:CC:DD:EE:FF --services   # list RFCOMM channels
  python3 buds_status.py AA:BB:CC:DD:EE:FF -c <channel> # listen and decode
Tip: disconnect the buds from your phone first, or the phone may hold the channel.
"""
import argparse
import datetime
import sys

try:
    import bluetooth  # pybluez2
except ImportError:
    sys.exit("pybluez2 missing: pip install pybluez2 (and apt install bluez libbluetooth-dev)")

FRAMES = {0xFD: 0xDD, 0xFE: 0xEE}  # SOM -> EOM

MSG_NAMES = {
    0x60: "STATUS_UPDATED",
    0x61: "EXTENDED_STATUS_UPDATED",
    0x77: "AMBIENT_MODE_UPDATED",
    0x78: "NOISE_CONTROLS_UPDATED",
    0x90: "TOUCH_UPDATED",
}


def crc16_xmodem(data: bytes) -> int:
    crc = 0
    for b in data:
        crc ^= b << 8
        for _ in range(8):
            crc = ((crc << 1) ^ 0x1021) if crc & 0x8000 else (crc << 1)
            crc &= 0xFFFF
    return crc


def iter_frames(buf: bytearray):
    """Pull complete frames out of buf (mutates it). Yields (msg_id, payload, crc_ok)."""
    while buf:
        if buf[0] not in FRAMES:
            del buf[0]  # resync
            continue
        if len(buf) < 3:
            return
        size = int.from_bytes(buf[1:3], "little") & 0x3FF
        total = 1 + 2 + size + 1
        if len(buf) < total:
            return
        frame = bytes(buf[:total])
        del buf[:total]
        if frame[-1] != FRAMES[frame[0]]:
            continue  # bad EOM, drop
        body = frame[3:-1]  # msg_id + payload + crc
        msg_id, payload, crc = body[0], body[1:-2], int.from_bytes(body[-2:], "little")
        yield msg_id, payload, crc16_xmodem(body[:-2]) == crc


def decode(msg_id: int, payload: bytes) -> str:
    # Best-effort guess. Verify the offsets for your model.
    if msg_id == 0x61 and len(payload) >= 4:
        return f"battery L={payload[2]}%  R={payload[3]}%"
    if msg_id == 0x60 and len(payload) >= 3:
        return f"battery L={payload[1]}%  R={payload[2]}%"
    return ""


def scan():
    print("Scanning (~10s)...")
    for addr, name in bluetooth.discover_devices(duration=8, lookup_names=True):
        flag = "  <-- buds?" if name and "bud" in name.lower() else ""
        print(f"{addr}  {name}{flag}")


def services(addr: str):
    for s in bluetooth.find_service(address=addr):
        if s.get("protocol") == "RFCOMM":
            print(f"channel {s['port']:>2}  {s.get('name')}  {s.get('service-classes')}")


def listen(addr: str, channel: int):
    sock = bluetooth.BluetoothSocket(bluetooth.RFCOMM)
    sock.connect((addr, channel))
    print(f"Connected to {addr} ch {channel}. Put the buds in and out, tap them... Ctrl+C to stop.")
    buf = bytearray()
    try:
        while True:
            buf += sock.recv(1024)
            for msg_id, payload, ok in iter_frames(buf):
                t = datetime.datetime.now().strftime("%H:%M:%S")
                name = MSG_NAMES.get(msg_id, f"0x{msg_id:02X}")
                print(f"{t} {name:<24} {'' if ok else '[CRC!] '}{decode(msg_id, payload)}  raw={payload.hex()}")
    except KeyboardInterrupt:
        pass
    finally:
        sock.close()


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("addr", nargs="?", help="Buds MAC address")
    p.add_argument("--scan", action="store_true")
    p.add_argument("--services", action="store_true")
    p.add_argument("-c", "--channel", type=int)
    a = p.parse_args()
    if a.scan:
        scan()
    elif a.addr and a.services:
        services(a.addr)
    elif a.addr and a.channel:
        listen(a.addr, a.channel)
    else:
        p.print_help()


if __name__ == "__main__":
    main()
