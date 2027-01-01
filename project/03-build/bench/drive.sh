#!/bin/sh
# Drive the chassis from the keyboard (guide visuals/first-drive, steps C5 and D).
# Copies mpy/drive.py to the ESP32 and starts it. Q stops the robot; then Ctrl-X closes this program.
# Another port:  ./drive.sh /dev/cu.usbserial-XX
cd "$(dirname "$0")" || exit 1
PORT="${1:-/dev/cu.usbserial-10}"
if [ ! -e "$PORT" ]; then
  echo "No ESP32 on $PORT. Is its USB cable in the socket marked UART? Ports now:"
  ls /dev/cu.usb* 2>/dev/null || echo "  none"
  exit 1
fi
exec .venv/bin/mpremote connect "$PORT" cp mpy/drive.py : + exec --no-follow "import drive; drive.keys()" + repl
