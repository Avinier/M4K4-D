#!/bin/sh
# Head expressions from the ESP32 (mpy/expressions.py), on the wiring of desk test 2.
#   ./head.sh yes no        ./head.sh show2 full        ./head.sh right30 yes        another port:  PORT=/dev/cu.usbserial-XX ./head.sh yes
cd "$(dirname "$0")" || exit 1
for w in "$@"; do case "$w" in *[!a-z0-9]*) echo "Only names, such as: yes no wobble show1 full right30"; exit 2 ;; esac; done
PORT="${PORT:-$(ls /dev/cu.* 2>/dev/null | grep usbserial)}"     # its number changes with the Mac's USB socket
case "$PORT" in *"
"*) echo "More than one USB serial device. Unplug the other one, or name the port:"; echo "$PORT"; exit 1 ;; esac
if [ ! -e "$PORT" ]; then
  echo "No ESP32 found${PORT:+ on $PORT}. Is its USB cable in the socket marked UART? Ports now:"
  ls /dev/cu.usb* 2>/dev/null || echo "  none"
  exit 1
fi
ARGS=$(printf "'%s'," "$@")
OUT=$(mktemp) || exit 1
trap 'rm -f "$OUT"' EXIT
.venv/bin/mpremote connect "$PORT" cp mpy/servo_line.py mpy/expressions.py : + exec "import expressions; expressions.run($ARGS)" | tee "$OUT"
grep -q '^PASS' "$OUT"
