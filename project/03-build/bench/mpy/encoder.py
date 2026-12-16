# MicroPython, one JGA25-370 encoder on the ESP32-S3 DevKitC (bench Lesson 4).
# Pins follow PCB-10 rev B for the LEFT motor: A on GPIO15, B on GPIO16,
# encoder supply from the 3V3 pin. On the bench motor R uses the same two pins
# (on the robot it gets GPIO6/7). The RGB LED on GPIO38 says when to turn.
# Copy once, then one function per run:
#   .venv/bin/mpremote connect <port> cp mpy/encoder.py :
#   .venv/bin/mpremote connect <port> exec "import encoder; encoder.handturn()"
#   .venv/bin/mpremote connect <port> exec "import encoder; encoder.turns()"   # motor on the supply at 2.0 V
#   .venv/bin/mpremote connect <port> exec "import encoder; encoder.run(cpr=1144)"
# Checked on the board 2026-12-16: creating machine.Encoder switches GPIO15/16
# to pull-up even if they were set to pull-down, so handturn() reads the pins
# with plain Pin polling and never starts the hardware counter.
import time
from machine import Pin, Encoder
import neopixel

A, B = 15, 16
_led = neopixel.NeoPixel(Pin(38), 1)


def _show(rgb):
    _led[0] = rgb
    _led.write()


def _wait_move(timeout, need=4):
    """Inputs pulled up. The LED shows the pins live: magenta = both high,
    red = A low, blue = B low, off = both low, so spinning flickers it.
    Returns once A and B both switch at least `need` times within one second."""
    a = Pin(A, Pin.IN, Pin.PULL_UP)
    b = Pin(B, Pin.IN, Pin.PULL_UP)
    time.sleep_ms(20)
    cols = {(1, 1): (12, 0, 12), (0, 1): (40, 0, 0), (1, 0): (0, 0, 40), (0, 0): (0, 0, 0)}
    la, lb = a.value(), b.value()
    _show(cols[(la, lb)])
    ea = eb = ta = tb = 0
    t0 = tick = time.ticks_ms()
    while time.ticks_diff(time.ticks_ms(), t0) < timeout * 1000:
        va, vb = a.value(), b.value()
        if va != la or vb != lb:
            ea += va != la
            eb += vb != lb
            la, lb = va, vb
            _show(cols[(va, vb)])
        if time.ticks_diff(time.ticks_ms(), tick) >= 1000:
            if ea >= need and eb >= need:
                return True
            ta += ea
            tb += eb
            ea = eb = 0
            tick = time.ticks_add(tick, 1000)
    _show((0, 0, 0))
    print("while waiting: A switched %d times, B %d times (pulled up)" % (ta, tb))
    return False


def _slot(pull, ms):
    a = Pin(A, Pin.IN, pull)
    b = Pin(B, Pin.IN, pull)
    time.sleep_ms(5)                      # let the line settle after changing the pull
    la, lb = a.value(), b.value()
    ea = eb = ha = hb = n = 0
    t0 = time.ticks_ms()
    while time.ticks_diff(time.ticks_ms(), t0) < ms:
        va, vb = a.value(), b.value()
        ea += va != la
        eb += vb != lb
        ha += va
        hb += vb
        la, lb = va, vb
        n += 1
    return ea, eb, 100 * ha // n, 100 * hb // n


def handturn(seconds=16, wait=900, slot=500):
    """Step C2. Spin the magnet disc at the back of the motor with a fingertip
    (the output shaft is too stiff to turn through the gearbox).
    Waits with a live LED (see _wait_move) until A and B both switch, then shows
    green and swaps the inputs between pulled up and pulled down every `slot` ms.
    A pulled-down window only counts when the windows either side of it switched,
    so a contact that comes and goes can't fake an open-collector result."""
    if wait and not _wait_move(wait):
        print("A and B never both switched in %d s (inputs pulled up). Either nothing turned,"
              " or the encoder has no supply or an output is not reaching 15/16." % wait)
        return
    _show((0, 30, 0))
    rows = []
    for i in range(int(seconds * 1000 // slot)):
        pull = Pin.PULL_UP if i % 2 == 0 else Pin.PULL_DOWN
        rows.append(_slot(pull, slot - 5))
    _show((0, 0, 0))
    moving = lambda r: r[0] >= 4 and r[1] >= 4
    ups = rows[0::2]
    used = [rows[i] for i in range(1, len(rows) - 1, 2) if moving(rows[i - 1]) and moving(rows[i + 1])]
    print("pulled up   A/B edges per window:", " ".join("%d/%d" % r[:2] for r in ups))
    print("pulled down A/B edges per window:", " ".join("%d/%d" % r[:2] for r in rows[1::2]))
    print("%d of %d pulled-up windows switched; %d pulled-down windows had switching on both sides"
          % (sum(1 for r in ups if moving(r)), len(ups), len(used)))
    if len(used) < 4:
        print("Too few good windows: the contact or the spinning was too patchy. Run it again.")
        return
    sw = sum(1 for r in used if moving(r))
    hi = max(max(r[2], r[3]) for r in used)
    print("of those, %d switched while pulled down (highest %d%% of the time high)" % (sw, hi))
    if sw >= 0.8 * len(used):
        print("Switches both ways: the encoder drives its outputs high itself"
              " (push-pull or its own pull-ups). PCB-10 R24-R27 stay unfitted.")
    elif sw == 0 and hi == 0:
        print("Switches only when pulled up: open-collector outputs with no pull-ups"
              " of their own. Fit PCB-10 R24-R27 (10 k).")
    else:
        print("Mixed result; send me these numbers before deciding R24-R27.")


def _delta(v, last):
    d = v - last
    if d > 32768:      # only matters if the count wraps at 16 bits
        d -= 65536
    elif d < -32768:
        d += 65536
    return d


def turns(timeout=900, settle=3, start=40, ignore=5):
    """Step C3, on the supply (the shaft is too stiff to turn by hand).
    LED blue: ready. Switch the supply output on; LED goes green once the count
    moves by at least `start` per quarter second. Switch it off after exactly ten
    flag turns; it ends once the count has moved less than `ignore` per quarter
    second for `settle` seconds (so a pressed, chattering contact can't keep it open).
    Counts from the moment it starts, with a 5 us glitch filter on both inputs."""
    e = Encoder(0, Pin(A), Pin(B), phases=4, filter_ns=5000)
    last = e.value()
    total, started, still, t_run = 0, False, 0, 0
    per = []
    _show((0, 0, 40))
    t0 = time.ticks_ms()
    while time.ticks_diff(time.ticks_ms(), t0) < timeout * 1000:
        time.sleep_ms(250)
        v = e.value()
        d = _delta(v, last)
        last = v
        total += d
        if not started:
            if abs(d) >= start:
                started = True
                t1 = time.ticks_ms()
                _show((0, 40, 0))
            else:
                continue
        per.append(d)
        if abs(d) < ignore:
            still += 1
            if still >= settle * 4:
                break
        else:
            still = 0
            t_run = time.ticks_diff(time.ticks_ms(), t1)
    e.deinit()
    _show((0, 0, 0))
    if not started:
        print("never started: no steady count in %d s" % timeout)
        return
    print("counts per second while running:", " ".join("%+d" % (4 * x) for x in per if abs(x) >= ignore))
    print("total %+d counts over ten turns -> %.1f per output turn" % (total, abs(total) / 10))
    print("x4 counting, 11 pulses per motor turn: gear ratio about %.2f : 1" % (abs(total) / 10 / 44))
    if t_run:
        print("ran about %.1f s: average %.0f counts/s, motor %.0f rpm"
              % (t_run / 1000, abs(total) / (t_run / 1000), abs(total) / 44 / (t_run / 1000) * 60))


def run(cpr=None, seconds=6):
    """Steps D2-D4. Start it, then switch the supply output on. Prints every second.
    Pass cpr = counts per output turn from turns() to get output-shaft rpm."""
    e = Encoder(0, Pin(A), Pin(B), phases=4, filter_ns=5000)
    last = e.value()
    rates = []
    for _ in range(seconds):
        time.sleep_ms(1000)
        v = e.value()
        d = _delta(v, last)
        last = v
        rates.append(d)
        motor_rpm = d / 44 * 60
        if cpr:
            print("%+7d counts/s | motor %+6.0f rpm | output %+6.1f rpm" % (d, motor_rpm, d / cpr * 60))
        else:
            print("%+7d counts/s | motor %+6.0f rpm" % (d, motor_rpm))
    e.deinit()
    moving = [r for r in rates if abs(r) > 0.8 * max(abs(x) for x in rates)] if any(rates) else []
    if moving and cpr:
        avg = sum(moving) / len(moving)
        print("steady: %+.0f counts/s = output %+.1f rpm" % (avg, avg / cpr * 60))
