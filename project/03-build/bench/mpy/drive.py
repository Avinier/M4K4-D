"""Chassis task 8: the first drive, on the bench supply and a USB cable (guide: visuals/first-drive).

THESE PINS ARE ONLY FOR THIS DRIVE. The ESP32 rides on its breadboard, and the short wires reach only the pins
on their own side of it: left IN1/IN2/SLP 8/15/10, right 40/45/42, as plugged in on 1 January (checked with wire_check.py). The speed sensors are not connected
(SENSORS = False). ENC needs other pins before they ever are: 15 now drives the left motor.
The finished robot's pins are in 04-hand-wired section 2 and stay as they are.

One function per guide step, from the bench folder (each ends by itself in under 30 seconds):
  .venv/bin/mpremote connect <port> cp mpy/drive.py : + exec "import drive; drive.hold()"     # C2, meter
  .venv/bin/mpremote connect <port> exec "import drive; drive.turn('L')"                      # C3, forward?
  .venv/bin/mpremote connect <port> exec "import drive; drive.full('L')"                      # C4, amps
  .venv/bin/mpremote connect <port> exec "import drive; drive.grip('L')"                      # C4, hold the tyre
Driving by keys, in a Terminal window of its own:  ./drive.sh

Limits that are choices, not measurements: 35 % power, 0.8 of full power per second when speeding up
(about 0.8 m/s2 if full power is 1 m/s, under the 1.2 of FW-B5), 0.6 s after the last key it stops.
"""
from machine import Pin, PWM, Encoder
import sys
import time
import select

SENSORS = False                     # speed sensors: wired at final integration (builder, 2027-01-01)
FORWARD = {'L': 1, 'R': 1}          # step C3: -1 for a wheel that ran backwards
SLEEP = (10, 42)                    # left, right
DRIVE = {'L': (8, 15), 'R': (40, 45)}
ENC = {'L': (15, 16), 'R': (48, 47)}
FULL = 65535
POWER = 0.35
UP, DOWN = 0.8, 1.2                 # share of full power per second, speeding up and slowing down
KEY_MS = 600                        # no key for this long: stop
TICK = 20


class Robot:
    def __init__(self):
        self.now = {'L': 0.0, 'R': 0.0}
        self.goal = {'L': 0.0, 'R': 0.0}
        self.total = {'L': 0, 'R': 0}
        self.slp = [Pin(p, Pin.OUT, value=0) for p in SLEEP]      # asleep before anything else
        self.pwm = {s: [PWM(Pin(p), freq=20000, duty_u16=0) for p in DRIVE[s]] for s in 'LR'}
        self.enc = {s: Encoder(i, Pin(ENC[s][0]), Pin(ENC[s][1]), phases=4, filter_ns=5000)
                    for i, s in enumerate('LR')} if SENSORS else {}
        self.last = {s: self.enc[s].value() for s in self.enc}
        for s in 'LR':
            self.put(s, 0)
        for p in self.slp:
            p.value(1)
        time.sleep_ms(2)

    def put(self, s, p):
        """Slow decay: one input stays high, the other is low for the share of time that drives. 0 brakes."""
        p = max(-1.0, min(1.0, p))
        self.now[s] = p
        a, b = self.pwm[s]
        p *= FORWARD[s]
        low = int((1 - abs(p)) * FULL)
        a.duty_u16(FULL if p >= 0 else low)
        b.duty_u16(low if p > 0 else FULL)

    def tick(self):
        """One step of 20 ms: move the power towards its goal, read both counters."""
        for s in 'LR':
            now, goal = self.now[s], self.goal[s]
            if now != goal:
                slowing = now * goal < 0 or abs(goal) < abs(now)
                step = (DOWN if slowing else UP) * TICK / 1000
                aim = 0.0 if now * goal < 0 else goal
                self.put(s, aim if abs(aim - now) <= step else now + (step if aim > now else -step))
        for s in self.enc:
            v = self.enc[s].value()
            d = v - self.last[s]
            self.last[s] = v
            self.total[s] += d - 65536 if d > 32768 else d + 65536 if d < -32768 else d
        time.sleep_ms(TICK)

    def go(self, left, right):
        self.goal['L'], self.goal['R'] = left, right

    def run(self, secs, say=0):
        """Keep going for secs. With say, return both counts for every say seconds."""
        rows, before = [], dict(self.total)
        start = mark = time.ticks_ms()
        while time.ticks_diff(time.ticks_ms(), start) < secs * 1000:
            self.tick()
            if say and time.ticks_diff(time.ticks_ms(), mark) >= say * 1000:
                rows.append({s: self.total[s] - before[s] for s in 'LR'})
                before, mark = dict(self.total), time.ticks_ms()
        return rows

    def stop(self):
        self.go(0.0, 0.0)
        while self.now['L'] or self.now['R']:
            self.tick()

    def close(self):
        for s in 'LR':
            self.put(s, 0)
        time.sleep_ms(200)
        for p in self.slp:
            p.value(0)
        for s in 'LR':
            for q in self.pwm[s]:
                q.duty_u16(0)
                q.deinit()
        for s in self.enc:
            self.enc[s].deinit()
        print('stopped, both boards asleep')


NAME = {'L': 'left', 'R': 'right'}


def hold(secs=25):
    """C2. All six signals high, which is 'brake', so nothing turns. Meter each at the driver board."""
    pins = [Pin(p, Pin.OUT, value=1) for p in DRIVE['L'] + DRIVE['R'] + SLEEP]
    print('signals high for', secs, 's: about 3.3 V from GND to IN1, IN2 and SLP on both boards')
    try:
        time.sleep(secs)
    finally:
        for p in reversed(pins):
            p.value(0)
        print('signals off')


def turn(side='L', power=POWER, secs=2.0):
    """C3. One wheel, forward. Look which way it turns."""
    r = Robot()
    try:
        print(NAME[side], 'wheel, forward,', int(power * 100), '% power')
        r.goal[side] = power
        r.run(secs)
        n = r.total[side]
        r.stop()
        if not SENSORS:
            print('forward = the top of the tyre moved towards the nose. Did it?')
            return
        print('speed sensor:', n, 'counts' if abs(n) > 100 else 'counts: NOT COUNTING, check its four wires')
        other = 'R' if side == 'L' else 'L'
        if abs(r.total[other]) > 100:
            print('the', NAME[other], 'sensor counted instead: the two sensors are swapped')
        return n
    finally:
        r.close()


def full(side='L', secs=8.0):
    """C4. One wheel at full power, in the air. Read the amps on the supply."""
    r = Robot()
    try:
        print(NAME[side], 'wheel, full power for', int(secs), 's: read the amps now')
        r.goal[side] = 1.0
        r.run(2.0)
        a, t = r.total[side], time.ticks_ms()
        r.run(secs - 2.0)
        rate = abs(r.total[side] - a) * 1000 / time.ticks_diff(time.ticks_ms(), t)
        r.stop()
        if not SENSORS:
            return
        print('speed:', round(rate), 'counts a second, about', round(rate / 1144 * 60), 'turns a minute')
        return rate
    finally:
        r.close()


def grip(side='L', power=POWER, secs=8.0):
    """C4. Hold the tyre still for a moment. A motor that is held back takes more current, so the amps on
    the supply go up. If they stay low while the wheel stands still, the wheel slips on the motor's shaft.
    With the speed sensors connected, the counter on the motor tells the same."""
    r = Robot()
    try:
        r.goal[side] = power
        r.run(1.0)
        if not SENSORS:
            print(NAME[side], 'wheel: count to two, hold the tyre still for two seconds, watch the amps')
            r.run(secs)
            r.stop()
            print('amps went up while you held it: HOLDS. They stayed low: it SLIPS on the shaft')
            return
        free = abs(r.run(0.6, 0.5)[0][side])
        print(NAME[side], 'wheel: hold the tyre still now, two seconds, then let go')
        rows = [abs(x[side]) for x in r.run(secs, 0.5)]
        r.stop()
        print('counts per half second: free', free, '| then', *rows)
        if free < 50:
            print('NOT COUNTING: this test needs the speed sensor')
        elif min(rows) < free * 0.1:
            print('HOLDS: the motor stopped with the wheel')
        else:
            print('the motor never stopped. If the wheel really stood still, it SLIPS on the shaft')
        return free, rows
    finally:
        r.close()


HELP = """
W forward   S back   A turn left   D turn right      hold the key down, let go to stop
SPACE stop now     + faster   - slower     Q quit
"""
MOVES = {'w': (1, 1), 's': (-1, -1), 'a': (-1, 1), 'd': (1, -1)}


def keys(power=POWER):
    """C5 and D. Drive from the keyboard. No key for 0.6 s, a lost cable or any error: it stops."""
    r = Robot()
    poll = select.poll()
    poll.register(sys.stdin, select.POLLIN)
    seen = time.ticks_ms()
    was, start = 'stopped', dict(r.total)
    print(HELP)
    print('power', int(power * 100), '%')
    try:
        while True:
            key = ''
            while poll.poll(0):                 # take the newest key, never a queue of old ones
                key = sys.stdin.read(1).lower()
                if key in ' q':
                    break
            if key and key in MOVES:
                left, right = MOVES[key]
                turning = 0.7 if left != right else 1.0
                r.go(left * power * turning, right * power * turning)
                seen = time.ticks_ms()
                if was != key:
                    was, start = key, dict(r.total)
            elif key == ' ':
                r.go(0.0, 0.0)
            elif key == 'q':
                break
            elif key and key in '+=-':
                power = max(0.2, min(0.6, power + (-0.05 if key == '-' else 0.05)))
                print('power', int(power * 100 + 0.5), '%')
            if time.ticks_diff(time.ticks_ms(), seen) > KEY_MS:
                r.go(0.0, 0.0)
            r.tick()
            if was != 'stopped' and not (r.now['L'] or r.now['R'] or r.goal['L'] or r.goal['R']):
                if SENSORS:
                    print(was.upper(), 'counts: left', r.total['L'] - start['L'], ' right', r.total['R'] - start['R'])
                was = 'stopped'
        r.stop()
    finally:
        r.close()
