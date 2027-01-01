#!/bin/sh
# Desk test 2: the three servos on one line from the ESP32 (mpy/servo_line.py, guide visuals/servo-line-esp32).
#   ./servos.sh wires|live|find|read|move|together      another port:  ./servos.sh find /dev/cu.usbserial-XX
cd "$(dirname "$0")" || exit 1
case "$1" in wires|live|find|read|move|together) ;; *) echo "Say one of: wires live find read move together"; exit 2 ;; esac
PORT="${2:-$(ls /dev/cu.* 2>/dev/null | grep usbserial)}"     # its number changes with the Mac's USB socket
case "$PORT" in *"
"*) echo "More than one USB serial device. Unplug the other one, or name the port:"; echo "$PORT"; exit 1 ;; esac
if [ ! -e "$PORT" ]; then
  echo "No ESP32 found${PORT:+ on $PORT}. Is its USB cable in the socket marked UART? Ports now:"
  ls /dev/cu.usb* 2>/dev/null || echo "  none"
  exit 1
fi
OUT=$(mktemp) || exit 1
trap 'rm -f "$OUT"' EXIT
.venv/bin/mpremote connect "$PORT" cp mpy/servo_line.py : + exec "import servo_line; servo_line.run('$1')" | tee "$OUT"
grep -q '^PASS' "$OUT"
