# MicroPython, Waveshare ESP32-S3-Zero (PCB-12 U1). Run from the Mac:
#   .venv/bin/mpremote connect <port> run mpy/zero_pads.py
# Gives each of GPIO1-9 its own steady level, so one meter probe on a pad names its GPIO:
# GPIO1-8 run PWM at n x 10 % duty (a meter on DC reads about n x 0.33 V), GPIO9 is held at 3.3 V.
# The on-board RGB LED (GPIO21) lights while the levels are on. Holds 10 minutes; Ctrl-C stops early.
# Expected pads (chip side up, USB-C at the top) are in the lesson 6 guide and the PCB-12 README.
import sys, gc, time, esp
from machine import Pin, PWM, freq
import neopixel

print("machine:", sys.implementation._machine)
print("cpu MHz:", freq() // 1_000_000)
print("flash MB:", esp.flash_size() / 1_048_576)
gc.collect()
print("free RAM MB:", round(gc.mem_free() / 1_048_576, 2))

pwms = []
high = None
led = neopixel.NeoPixel(Pin(21), 1)
try:
    for n in range(1, 9):
        pwms.append(PWM(Pin(n), freq=2000, duty_u16=65535 * n // 10))
    high = Pin(9, Pin.OUT, value=1)
    print()
    print("GPIO  expected on the meter")
    for n in range(1, 9):
        print(f"  {n}   {0.33 * n:.2f} V")
    print("  9   3.30 V (steady)")
    print()
    led[0] = (0, 30, 0)
    led.write()
    for minute in range(10, 0, -1):
        print(f"Levels on. {minute} min left; Ctrl-C to stop.")
        time.sleep(60)
finally:
    for p in pwms:
        p.deinit()
    for n in range(1, 10):
        Pin(n, Pin.IN)
    led[0] = (0, 0, 0)
    led.write()
    print("Levels off; GPIO1-9 back to inputs.")
