#!/bin/sh
# Watch the driver-board wires live while you push them in (mpy/wire_check.py). USB only, motor supply off.
# Ctrl-C ends it. Another port:  ./wires.sh /dev/cu.usbserial-XX
cd "$(dirname "$0")" || exit 1
PORT="${1:-/dev/cu.usbserial-10}"
[ -e "$PORT" ] || { echo "No ESP32 on $PORT. Is the USB cable in?"; exit 1; }
exec .venv/bin/mpremote connect "$PORT" cp mpy/wire_check.py : + exec "import wire_check; wire_check.live(${2:-600})"
