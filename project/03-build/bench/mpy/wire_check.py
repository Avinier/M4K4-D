"""First drive, after step B2: do the driver-board wires make contact? USB only, motor supply off.

Each input of the DRV8833 has its own resistor to ground: about 75 k on IN1 and IN2 (two joined), 500 k on SLP.
Charge a pin, let go, look again: a wired pin is pulled down within microseconds, an empty one stays high.
It needs the board's ground wire too: without it, none of that board's wires show up.
Nothing can turn: a pin is high for 50 microseconds at a time, never two together.

  ./wires.sh                                                   live, in a Terminal window of its own
  .venv/bin/mpremote connect <port> run mpy/wire_check.py      one look
Any pin below will do, it says what it finds there. Pin 14 is skipped: it is pulled down with no wire on it
(seen 2027-01-01, whatever was plugged in; cause unknown), so don't use it.
"""
from machine import Pin, ADC
import time

LEFT = (4, 5, 6, 7, 15, 16, 17, 18, 8, 3, 46, 9, 10, 11, 12, 13)
RIGHT = (1, 2, 42, 41, 40, 39, 45, 48, 47, 21)  # not 0 and 38 (button, light), never 35 to 37 (the ESP32's memory)


def contact(p, n=20):
    low = 0
    for _ in range(n):
        Pin(p, Pin.OUT, value=1)
        time.sleep_us(50)
        q = Pin(p, Pin.IN, None)
        time.sleep_us(300)
        low += 1 - q.value()
    return low == n


def kind(p):
    """IN or SLP, from how hard it pulls against the ESP32's own weak pull-up."""
    if p == 46:
        return 'wire'
    if p > 20:                                 # can't measure volts here: IN falls at once, SLP takes about 5 us
        low = 0
        for _ in range(20):
            Pin(p, Pin.OUT, value=1)
            time.sleep_us(50)
            low += 1 - Pin(p, Pin.IN, None).value()
        return 'IN' if low > 10 else 'SLP'
    a = ADC(Pin(p, Pin.IN, Pin.PULL_UP), atten=ADC.ATTN_11DB)
    Pin(p, Pin.IN, Pin.PULL_UP)
    time.sleep_ms(5)
    raw = sum(a.read_u16() for _ in range(32)) // 32
    Pin(p, Pin.IN, None)
    return 'IN' if raw < 56000 else 'SLP'


def look():
    return tuple(tuple((p, kind(p)) for p in row if contact(p)) for row in (LEFT, RIGHT))


def say(state):
    done = all(sorted(k for _, k in row) == ['IN', 'IN', 'SLP'] for row in state)
    left, right = (',  '.join('%s on pin %d' % (k, p) for p, k in row) or 'nothing yet' for row in state)
    print('LEFT ', left, '  | RIGHT ', right, '   ALL SIX GOOD' if done else '')


def check():
    for p in LEFT + RIGHT:
        Pin(p, Pin.IN, None)
    say(look())


def live(secs=600):
    """Keep looking. A new line whenever something changes, with a beep when a wire makes contact."""
    for p in LEFT + RIGHT:
        Pin(p, Pin.IN, None)
    print('Push the wires now. A line appears when something changes; Ctrl-C ends it.')
    shown, before = None, 0
    end = time.ticks_add(time.ticks_ms(), secs * 1000)
    while time.ticks_diff(end, time.ticks_ms()) > 0:
        now = look()
        time.sleep_ms(60)
        if now != shown and now == look():          # the same twice: not just a wiggle
            n = len(now[0]) + len(now[1])
            print('\a' if n > before else '', end='')
            say(now)
            shown, before = now, n


if __name__ == '__main__':
    check()
