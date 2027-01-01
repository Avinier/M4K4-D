"""Desk test 2: neck, tilt and roll servo on one line, driven by the ESP32 itself (04-hand-wired sections 2 and 7).

One pin sends (open drain) and hears: 12, or 11 if only that one makes contact. It sits on the servos' white wire,
with 1 k from that wire to 3V3 and 100 ohm in the ground wire to the servos. One pin is enough (2 January 2027: 5,000
of 5,000 own messages heard at 1 Mbps); the second wire, on the other pin, does no harm. Supply 7.0 V, 1 A. Guide: visuals/servo-line-esp32.
Run from project/03-build/bench:

    ./servos.sh wires       supply off: is every wire on the breadboard making contact?
    ./servos.sh live        the same, shown live while you push the wires in
    ./servos.sh find        exactly servos 1, 2 and 3 answer
    ./servos.sh read        10,000 reads from each, taking turns
    ./servos.sh move        one after the other, small and slow
    ./servos.sh together    all three at once, still reading

Every command ends with PASS or FAIL. The moves switch torque off at the end, also after Ctrl-C or an error.
Same limits as three_servos.py (desk test 1). It touches no other pin, so the motor wires can stay in.
"""
from machine import ADC, Pin, UART, mem32
import time

PINS = (12, 11)                            # first choice first
PIN_REG = 0x60004000 + 0x74                # ESP32-S3 GPIO_PINn_REG, + 4 n; bit 2 = open drain. machine.UART has no such option
NAMES = {1: 'neck', 2: 'tilt', 3: 'roll'}
IDS = (1, 2, 3)
MAX_SUPPLY, MIN_SUPPLY = 7.6, 6.0          # V. The head servos are rated to 7.4 V
TURN = 4096
DELTA, SPEED, ACCEL, TORQUE, SETTLE = 200, 400, 20, 300, 1500   # 18 degrees, counts/s, -, 30 %, ms per swing
CLOSE = 40                                 # counts (3.5 degrees)
WAIT = 5000                                # us for a whole answer; a good one takes well under 1000

# Feetech STS memory table
MIN_ANGLE, MAX_ANGLE, MODE, TORQUE_ON, ACC, TORQUE_LIMIT = 9, 11, 33, 40, 41, 48
POS, VOLT, TEMP, STATUS = 56, 62, 63, 65
STATUS_BITS = ((1, 'voltage'), (2, 'angle sensor'), (4, 'overheat'), (8, 'over-current'), (32, 'overload'))


HELD_UP = 'something holds row B up. Output OFF now. If it was on: the servos\' black wire has no contact with the ' \
          'black clip, and their 7 V comes in through the data wire. If it was off: the two resistors are swapped, or the ' \
          '3V3 wire is in row B.'


class Lost(Exception):
    """One question without a clean answer."""


class Stop(Exception):
    """A reason not to go on."""


def packet(sid, ins, par):
    body = bytes([sid, len(par) + 2, ins]) + bytes(par)
    return b'\xff\xff' + body + bytes([~sum(body) & 0xFF])


def gap(pos, goal):
    """Shortest way from goal to pos."""
    return (pos - goal + TURN // 2) % TURN - TURN // 2


def deg(counts):
    return counts * 360 / TURN


def flags(bits):
    return ', '.join([n for b, n in STATUS_BITS if bits & b]) or 'none'


# ------------------------------------------------------------------ the breadboard

def rest_volts(pin):
    """Volts on a pin that only the ESP32's own weak resistor pulls to ground."""
    adc = ADC(Pin(pin, Pin.IN), atten=ADC.ATTN_11DB)
    Pin(pin, Pin.IN, Pin.PULL_DOWN)
    time.sleep_ms(2)
    return sum([adc.read_uv() for _ in range(16)]) / 16e6


def line_pin():
    """The first pin that finds the 3.3 V of row B, or None."""
    for p in PINS:
        if rest_volts(p) > 2.3:
            return p
    return None


def joined():
    """Are both pins on the same row? Works without the 3V3 wire too."""
    a = Pin(PINS[0], Pin.IN, Pin.PULL_UP)
    b = Pin(PINS[1], Pin.IN, Pin.PULL_UP)
    time.sleep_ms(1)
    rest = a.value()
    b.init(Pin.OPEN_DRAIN, value=0, drive=Pin.DRIVE_0)             # its weakest setting
    time.sleep_ms(1)
    low = a.value()
    b.init(Pin.IN, None)
    return bool(rest and not low)


def pull_low(p):
    """Volts on the line while the pin pulls down weakly: 1 k gives in, 100 ohm or a bare 3V3 wire doesn't."""
    adc = ADC(Pin(p, Pin.IN), atten=ADC.ATTN_11DB)
    pin = Pin(p, Pin.OPEN_DRAIN, value=0, drive=Pin.DRIVE_0)
    time.sleep_us(500)
    low = sum([adc.read_uv() for _ in range(8)]) / 8e6
    pin.init(Pin.OPEN_DRAIN, value=1, drive=Pin.DRIVE_2)
    return low


def check_wires():
    p = line_pin()
    if p is None:
        if joined():
            return 'pins 11 and 12 reach row B, but no 3.3 V does. Push in again: the 3V3 wire, both legs of the 1 k.'
        return 'pin 12 doesn\'t reach row B, or row B has no 3.3 V. Push in again, at the ESP32 first: 12, then the 3V3 wire ' \
               'and both legs of the 1 k.'
    low = pull_low(p)
    print('  pin %d is on the line (one pin is enough). Pulling down gives %.1f V (under 1 is right)' % (p, low))
    if low > 1.0:
        return HELD_UP
    return None


def live(seconds=600):
    """Supply off. Shows the contacts while you push the wires in. Ends by itself when all is good."""
    print('Push the wires in; this line changes as soon as one makes contact. Ctrl-C ends it.')
    t0, before, steady = time.ticks_ms(), None, 0
    while time.ticks_diff(time.ticks_ms(), t0) < seconds * 1000:
        p = line_pin()
        if p:
            now = 'ALL GOOD' if pull_low(p) < 1.0 else 'the resistors are swapped, or 3V3 is in row B'
        elif joined():
            now = '11 and 12 ok, 3V3 or 1 k LOOSE'
        else:
            now = '12 LOOSE, or no 3V3 yet'
        if now != before:
            print('  ' + now)
            before, steady = now, 0
        steady += 1
        if now == 'ALL GOOD' and steady > 30:      # about 5 s without a wobble
            return None
        time.sleep_ms(150)
    return 'time is up.'


# ------------------------------------------------------------------ the line

class Line:
    def __init__(self):
        p = self.pin = line_pin()
        if p is None:
            raise Stop('no contact with row B. Output off, then ./servos.sh wires.')
        if pull_low(p) > 1.0:              # seen 2 January 2027: servos without ground push their 7 V into the data wire
            raise Stop(HELD_UP)
        Pin(p, Pin.OPEN_DRAIN, value=1, drive=Pin.DRIVE_2)
        self.uart = UART(1, 1000000, tx=p, rx=p, rxbuf=512, timeout=0)
        reg = PIN_REG + 4 * p
        mem32[reg] |= 4                    # the line is only ever pulled low, never pushed high
        if not mem32[reg] & 4:
            raise Stop('pin %d did not switch to open drain' % p)
        time.sleep_ms(2)
        self.ask_pos = {s: packet(s, 2, (POS, 2)) for s in IDS}
        self.good = {s: 0 for s in IDS}
        self.bad = {s: {} for s in IDS}

    def close(self):
        self.uart.deinit()
        Pin(self.pin, Pin.IN, None)

    def ask(self, pkt, n, answer=True):
        """Send; hear our own message first; then the answer with n bytes in it."""
        u, k = self.uart, len(pkt)
        while u.any():
            u.read()
        u.write(pkt)
        want = k + (n + 6 if answer else 0)
        t0 = time.ticks_us()
        while u.any() < want and time.ticks_diff(time.ticks_us(), t0) < WAIT:
            pass
        got = u.read(want) or b''
        if got[:k] != pkt:
            raise Lost('our own message came back damaged' if len(got) >= k else 'our own message not heard')
        if not answer:
            return None
        a = got[k:]
        if not a:
            raise Lost('no answer')
        if len(a) < n + 6:
            raise Lost('answer cut short')
        if a[:2] != b'\xff\xff' or a[2] != pkt[2] or a[3] != n + 2 or (~sum(a[2:-1]) & 0xFF) != a[-1]:
            raise Lost('answer damaged')
        return a[5:-1]

    def r1(self, sid, addr):
        return self.ask(packet(sid, 2, (addr, 1)), 1)[0]

    def r2(self, sid, addr):
        a = self.ask(packet(sid, 2, (addr, 2)), 2)
        return a[0] | a[1] << 8

    def w(self, sid, addr, *data):
        self.ask(packet(sid, 3, (addr,) + data), 0)

    def pos(self, sid):
        """Counted read. None if the answer was lost."""
        try:
            a = self.ask(self.ask_pos[sid], 2)
        except Lost as e:
            why = str(e)
            self.bad[sid][why] = self.bad[sid].get(why, 0) + 1
            return None
        self.good[sid] += 1
        v = a[0] | a[1] << 8
        return -(v & 0x7FFF) if v & 0x8000 else v

    def failed(self, sid=None):
        return sum([sum(self.bad[s].values()) for s in ((sid,) if sid else IDS)])

    def report(self):
        for s in IDS:
            n = self.failed(s)
            print('  %d %s  %6d reads, %d failed' % (s, NAMES[s], self.good[s] + n, n))
            for why, k in self.bad[s].items():
                print('           %d x %s' % (k, why))


def check_supply(line):
    for s in IDS:
        v = line.r1(s, VOLT) / 10
        if v > MAX_SUPPLY:
            raise Stop('%.1f V at the %s servo. The head servos take 7.4 V at most. Output off, then set 7.00 V.'
                       % (v, NAMES[s]))
        if v < MIN_SUPPLY:
            raise Stop('only %.1f V at the %s servo. Set the supply to 7.00 V; if it is, a plug is loose.' % (v, NAMES[s]))


def there(line, sid):
    try:
        line.ask(packet(sid, 1, ()), 0)
        return True
    except Lost as e:
        if 'our own' in str(e):
            raise Stop('the ESP32 doesn\'t hear its own message (%s). Output off, then ./servos.sh wires.' % e)
        return str(e) != 'no answer'       # something answered, if only badly


def need_all(line):
    missing = [NAMES[s] for s in IDS if not there(line, s)]
    if missing:
        raise Stop('no answer from ' + ', '.join(missing) + '. Run find first.')
    check_supply(line)


# ------------------------------------------------------------------ the commands

def find(line):
    print('Asking every number from 0 to 252...')
    found = [s for s in range(253) if there(line, s)]
    for s in found:
        if s in NAMES:
            print('  %d %s  %.1f V  %d C  at %d deg  errors: %s' % (
                s, NAMES[s], line.r1(s, VOLT) / 10, line.r1(s, TEMP), deg(line.r2(s, POS)), flags(line.r1(s, STATUS))))
        else:
            print('  %d ?  answers, but no servo of ours has this number' % s)
    if found == list(IDS):
        check_supply(line)
        return None
    missing = [NAMES[s] for s in IDS if s not in found]
    if len(missing) == 3:
        return 'nobody answers. Is the output on? Then the ground wire through the 100 ohm, then the white wire.'
    return 'missing: ' + ', '.join(missing) if missing else 'an extra number answers.'


def read(line, count=10000):
    need_all(line)
    print('%d reads from each servo, taking turns...' % count)
    t0 = time.ticks_ms()
    for i in range(count):
        for s in IDS:
            line.pos(s)
        if (i + 1) % max(1, count // 4) == 0:
            print('  %d reads, %d failed' % ((i + 1) * 3, line.failed()))
        if line.failed() >= 100:
            print('  Stopped early: 100 failures are enough to know.')
            break
    print('Done in %.1f s' % (time.ticks_diff(time.ticks_ms(), t0) / 1000))
    line.report()
    return 'some answers were lost or damaged.' if line.failed() else None


def centre_for(line, sid):
    bits = line.r1(sid, STATUS)
    if bits:
        raise Stop('the %s servo reports: %s. Not moving.' % (NAMES[sid], flags(bits)))
    if line.r1(sid, MODE):
        raise Stop('the %s servo is not in position mode. Not moving.' % NAMES[sid])
    lo, hi = line.r2(sid, MIN_ANGLE), line.r2(sid, MAX_ANGLE)
    if hi <= lo:
        lo, hi = 0, TURN - 1
    start = line.r2(sid, POS)
    if start >= TURN or min(start, TURN - 1 - start) < 30:    # it could set off the long way round
        raise Stop('the %s servo sits right on its zero point. Not moving. Output off, turn its shaft a quarter turn '
                   'by hand, output on, try again.' % NAMES[sid])
    return min(max(start, lo + DELTA + 50), hi - DELTA - 50)


def sweep(line, moving, path):
    """Swing the servos in `moving` through `path` (counts from each one's centre). True if all arrived."""
    centre = {s: centre_for(line, s) for s in moving}
    arrived = True
    try:
        for s in moving:
            line.w(s, TORQUE_LIMIT, TORQUE & 0xFF, TORQUE >> 8)
            line.w(s, TORQUE_ON, 1)        # first torque, then goals: torque-on resets the goal
        for step in path:
            par = [ACC, 7]
            for s in moving:
                g = centre[s] + step
                par += [s, ACCEL, g & 0xFF, g >> 8, 0, 0, SPEED & 0xFF, SPEED >> 8]
            line.ask(packet(0xFE, 0x83, par), 0, answer=False)     # one message, all start together
            t0, last = time.ticks_ms(), {}
            while time.ticks_diff(time.ticks_ms(), t0) < SETTLE:
                for s in IDS:
                    p = line.pos(s)
                    if p is None or s not in moving:
                        continue
                    last[s] = p
                    if abs(gap(p, centre[s])) > DELTA + 150:
                        raise Stop('the %s servo ran past its range. Output off and on, then try again.' % NAMES[s])
            words = []
            for s in moving:
                off = gap(last[s], centre[s] + step) if s in last else None
                arrived = arrived and off is not None and abs(off) <= CLOSE
                words.append(NAMES[s] + (' no answer' if off is None else ' %+d' % off))
            print('  %+4d deg   off by (counts): %s' % (round(deg(step)), ', '.join(words)))
    finally:
        for s in moving:
            for _ in range(5):             # each servo by itself, so one silent servo can't keep the others on
                try:
                    line.w(s, TORQUE_ON, 0)
                    break
                except Lost:
                    time.sleep_ms(20)
            else:
                arrived = False
                print('  COULD NOT SWITCH OFF the %s servo: supply OUTPUT off now.' % NAMES[s])
    return arrived


def finish(line, arrived):
    line.report()
    print('  ' + ', '.join(['%s %d C' % (NAMES[s], line.r1(s, TEMP)) for s in IDS]))
    wrong = ['%s: %s' % (NAMES[s], flags(b)) for s, b in [(s, line.r1(s, STATUS)) for s in IDS] if b]
    if wrong:
        print('  errors: ' + '; '.join(wrong))
    return None if arrived and not line.failed() and not wrong else 'look at the lines above.'


def move(line):
    need_all(line)
    for s in IDS:
        centre_for(line, s)                # find a reason not to move before the first one starts
    arrived = True
    for s in IDS:
        print('Now the %s servo (%d)' % (NAMES[s], s))
        arrived = sweep(line, (s,), (0, DELTA, -DELTA, 0)) and arrived
    return finish(line, arrived)


def together(line):
    need_all(line)
    print('All three together')
    return finish(line, sweep(line, IDS, (0, DELTA, -DELTA, DELTA, -DELTA, 0)))


def run(name, *args):
    line = None
    try:
        if name in ('wires', 'live'):
            fault = (check_wires if name == 'wires' else live)()
        else:
            line = Line()
            fault = {'find': find, 'read': read, 'move': move, 'together': together}[name](line, *args)
    except Stop as e:
        fault = str(e)
    except Lost as e:
        fault = 'the line broke off (%s). Output off, check the plugs, then find.' % e
    except KeyboardInterrupt:
        fault = 'stopped by hand.'
    finally:
        if line:
            line.close()
    print('FAIL: ' + fault if fault else 'PASS: ' + name)
    return not fault
