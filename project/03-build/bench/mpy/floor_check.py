# MicroPython, rear floor sensor (TCRT5000) on the ESP32-S3: signal on GPIO5, LED switch on GPIO4.
# On its module (LED always on, 10k on the board): VCC 3V3, GND G, AO 5.
# Bare on the robot (chassis-todo task 4): A -> 100 ohm -> 3V3, K -> 4, C -> 5, E -> G. The ESP32's
# own weak pull-up (about 45k) stands in for the controller board's 10k, so light floors read near 0 V.
#   .venv/bin/mpremote connect <port> cp mpy/floor_check.py :
#   .venv/bin/mpremote connect <port> exec "import floor_check as f; f.module(20)"
#   .venv/bin/mpremote connect <port> exec "import floor_check as f; f.bare(20)"
# Low volts = floor seen. High volts (near 3.3) = no floor, a cut wire or a dead LED: the robot stops.
import time
from machine import ADC, Pin

OUT, LED = 5, 4


def _adc(pull):
    a = ADC(Pin(OUT), atten=ADC.ATTN_11DB)
    if pull:
        Pin(OUT, Pin.IN, Pin.PULL_UP)
    return a


def _v(a, n=64):
    return sum(a.read_uv() for _ in range(n)) / n / 1e6


def _bar(v):
    k = max(0, min(33, int(v * 10 + .5)))
    return "#" * k + "." * (33 - k)


def module(seconds=20, every_ms=400):
    """Sensor still on its module: print the volts at AO. Its LED cannot be switched off."""
    a = _adc(False)
    t0, lo, hi = time.ticks_ms(), 9.0, 0.0
    while time.ticks_diff(time.ticks_ms(), t0) < seconds * 1000:
        v = _v(a)
        lo, hi = min(lo, v), max(hi, v)
        print("%5.1fs %.2f V %s" % (time.ticks_diff(time.ticks_ms(), t0) / 1000, v, _bar(v)))
        time.sleep_ms(every_ms)
    print("lowest %.2f V, highest %.2f V" % (lo, hi))


def bare(seconds=20, every_ms=400):
    """Bare sensor: LED off, LED on, and the drop between them (the signal)."""
    a, led = _adc(True), Pin(LED, Pin.OUT, value=1)
    t0, lo, hi = time.ticks_ms(), 9.0, -9.0
    try:
        while time.ticks_diff(time.ticks_ms(), t0) < seconds * 1000:
            led(1)
            time.sleep_ms(2)
            off = _v(a, 32)
            led(0)
            time.sleep_ms(2)
            on = _v(a, 32)
            led(1)
            s = off - on
            lo, hi = min(lo, s), max(hi, s)
            note = "  much stray light, or a short" if off < 2.5 else ""
            print("%5.1fs off %.2f V on %.2f V signal %.2f V %s%s" % (
                time.ticks_diff(time.ticks_ms(), t0) / 1000, off, on, s, _bar(s), note))
            time.sleep_ms(every_ms)
    finally:
        Pin(LED, Pin.IN)
    print("signal: lowest %.2f V, highest %.2f V" % (lo, hi))
