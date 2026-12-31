# MicroPython, nose of the robot on the ESP32-S3: distance sensor (Sharp GP2Y0A21) and touch chip (DRV5055).
#   Distance: 5 V sensor -> 10k -> GPIO1 -> 10k + 10k -> GND, so the pin sees two thirds of its volts.
#             The controller board uses 10k / 22k instead: set GAIN = 32 / 22 there.
#   Touch:    chip on 3V3, OUT -> GPIO2. The magnet must make the volts go UP when the cap is pushed.
# Guide: visuals/nose-sensor. Not run on the ESP32 yet (logic checked on the Mac, 2026-12-30).
#   .venv/bin/mpremote connect <port> cp mpy/nose.py :
#   .venv/bin/mpremote connect <port> exec "import nose; nose.distance(30)"
# In step order: distance() (A3, B4, D1), teach(cm) (D2), go() (D3). read() is for the drive program.
# touch(), both(), rest() and presses() are only for the touch chip, which the guide no longer has.
import json
import time
from machine import ADC, Pin

DIST, TOUCH = 1, 2
TOUCH_FITTED = False                       # no touch chip on the robot for now; True once it's wired (then run rest())
GAIN = 3 / 2
STOP_CM, SLOW_CM, CLEAR_CM = 20, 40, 30    # stop under 20; after a stop, go on only past 30
PRESS_V, RELEASE_V = 0.18, 0.10            # rise over the resting volts (12 mT at 15 mV/mT)
FILE = "nose.json"

_a = {}
_s = {"pressed": False, "stopped": False}
try:
    with open(FILE) as f:
        CAL = json.load(f)
except (OSError, ValueError):
    CAL = {"points": [], "rest": None}


def _adc(pin):
    if pin not in _a:
        _a[pin] = ADC(Pin(pin), atten=ADC.ATTN_11DB)
        if pin == TOUCH:                   # weak pull-down: a pulled-off wire reads 0 V
            Pin(pin, Pin.IN, Pin.PULL_DOWN)
    return _a[pin]


def _median(pin, n=15, gap_ms=3):          # 45 ms, a little more than one distance reading (38 ms)
    a, v = _adc(pin), []
    for _ in range(n):
        v.append(a.read_uv())
        time.sleep_ms(gap_ms)
    return sorted(v)[n // 2] / 1e6


def dist_volts():
    return _median(DIST) * GAIN


def touch_volts():
    return _median(TOUCH, 9, 1)


def _save():
    with open(FILE, "w") as f:
        json.dump(CAL, f)


def to_cm(v):
    """Volts to centimetres: your taught points if there are two or more, else the usual curve."""
    if v < 0.3:
        return 99.0
    p = sorted(CAL["points"])              # [volts, cm], farthest first
    if len(p) < 2:
        return min(99.0, 27.7 * v ** -1.2)
    i = 0
    while i < len(p) - 2 and v > p[i + 1][0]:
        i += 1
    (v0, c0), (v1, c1) = p[i], p[i + 1]    # 1/cm is close to a straight line in volts
    q = 1 / c0 + (1 / c1 - 1 / c0) * (v - v0) / (v1 - v0)
    return max(5.0, min(99.0, 1 / q)) if q > 0 else 99.0


def read():
    """One reading for the drive program: cm, pressed, fault, and say = GO, SLOW or STOP."""
    vd, vt, rest = dist_volts(), touch_volts() if TOUCH_FITTED else None, CAL["rest"]
    fault = None
    if not TOUCH_FITTED:
        _s["pressed"] = False
    elif rest is None:
        fault = "touch not taught, run rest()"
    elif vt < 0.15:
        fault = "touch wire off"
    else:
        rise = vt - rest
        _s["pressed"] = rise > (RELEASE_V if _s["pressed"] else PRESS_V)
    if vd < 0.03 and not fault:
        fault = "distance wire off?"
    cm = to_cm(vd)
    _s["stopped"] = bool(fault or _s["pressed"] or cm < (CLEAR_CM if _s["stopped"] else STOP_CM))
    say = "STOP" if _s["stopped"] else "SLOW" if cm < SLOW_CM else "GO"
    return {"cm": cm, "dist_v": vd, "touch_v": vt, "pressed": _s["pressed"], "fault": fault, "say": say}


def _bar(v):
    k = max(0, min(33, int(v * 10 + 0.5)))
    return "#" * k + "." * (33 - k)


def _watch(seconds, every_ms, line):
    t0 = time.ticks_ms()
    while time.ticks_diff(time.ticks_ms(), t0) < seconds * 1000:
        print("%5.1fs %s" % (time.ticks_diff(time.ticks_ms(), t0) / 1000, line()))
        time.sleep_ms(every_ms)


def distance(seconds=30):
    """A3, B4, D1: the sensor's own volts. About 0.4 V at 80 cm, 2.3 V at 10 cm, falling again closer in."""
    def line():
        v = dist_volts()
        return "%.2f V  about %2d cm  %s" % (v, to_cm(v), _bar(v))
    _watch(seconds, 250, line)


def touch(seconds=30):
    """The touch chip's volts. About 1.65 V with no magnet near; must rise with the dotted side near."""
    lo, hi = [9.0], [0.0]

    def line():
        v = touch_volts()
        lo[0], hi[0] = min(lo[0], v), max(hi[0], v)
        return "%.2f V  %s%s" % (v, _bar(v), "  wire off" if v < 0.15 else "")
    _watch(seconds, 200, line)
    print("lowest %.2f V, highest %.2f V" % (lo[0], hi[0]))


def both(seconds=30):
    """Both sensors side by side."""
    if TOUCH_FITTED:
        _watch(seconds, 300, lambda: "distance %.2f V   touch %.2f V" % (dist_volts(), touch_volts()))
    else:
        _watch(seconds, 300, lambda: "distance %.2f V" % dist_volts())


def teach(cm):
    """D2: something flat stands cm centimetres in front of the cap. Stores what the sensor reads."""
    v = sorted(dist_volts() for _ in range(15))[7]
    CAL["points"] = [p for p in CAL["points"] if p[1] != cm] + [[round(v, 3), cm]]
    _save()
    p = sorted(CAL["points"], key=lambda q: q[1])
    print("%d cm = %.2f V. Taught:" % (cm, v), ", ".join("%d cm %.2f V" % (c, x) for x, c in p))
    if any(a[0] <= b[0] for a, b in zip(p, p[1:])):
        print("NOT IN ORDER: nearer must read higher. Do the odd one again.")


def rest():
    """Hands off the cap. Stores the touch chip's resting volts."""
    v = sorted(touch_volts() for _ in range(25))[12]
    if 0.5 < v < 2.8:
        CAL["rest"] = round(v, 3)
        _save()
        print("rest = %.2f V, a press counts from %.2f V" % (v, v + PRESS_V))
    else:
        print("%.2f V is not a resting value: check white, black and blue, and that nothing pushes the cap" % v)


def presses(want=20, seconds=90):
    """Counts presses and full releases of the cap."""
    if CAL["rest"] is None:
        print("run rest() first")
        return
    n, down, top, t0 = 0, False, 0.0, time.ticks_ms()
    while n < want and time.ticks_diff(time.ticks_ms(), t0) < seconds * 1000:
        rise = touch_volts() - CAL["rest"]
        top = max(top, rise)
        if not down and rise > PRESS_V:
            down = True
        elif down and rise < RELEASE_V:
            down, n = False, n + 1
            print("press", n, "released, highest rise %.2f V" % top)
            top = 0.0
    print("%d of %d presses, each one released" % (n, want), "PASS" if n == want else "NOT DONE")


def go(seconds=60):
    """D3: what the robot would do."""
    def line():
        r = read()
        why = r["fault"] or ("cap pressed" if r["pressed"] else "")
        t = "touch %.2f V" % r["touch_v"] if TOUCH_FITTED else "no touch chip"
        return "%-4s  %2d cm  %s  %s" % (r["say"], r["cm"], t, why)
    _watch(seconds, 150, line)
