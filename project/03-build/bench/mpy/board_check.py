# MicroPython, ESP32-S3-DevKitC-1. Run from the Mac:
#   .venv/bin/mpremote connect <port> run mpy/board_check.py
# Prints the chip, flash and free RAM (PSRAM shows up as several MB free),
# then cycles the on-board RGB LED. The v1.1 board has the LED on GPIO38;
# the v1.0 board had it on GPIO48, so a dark LED here points at a v1.0 board.
import sys, gc, time, esp
from machine import Pin, freq
import neopixel

print("machine:", sys.implementation._machine)
print("cpu MHz:", freq() // 1_000_000)
print("flash MB:", esp.flash_size() / 1_048_576)
gc.collect()
print("free RAM MB:", round(gc.mem_free() / 1_048_576, 2))

led = neopixel.NeoPixel(Pin(38), 1)
for name, colour in (("red", (40, 0, 0)), ("green", (0, 40, 0)), ("blue", (0, 0, 40))):
    print("LED", name)
    led[0] = colour
    led.write()
    time.sleep(1.5)
led[0] = (0, 0, 0)
led.write()
print("done")
