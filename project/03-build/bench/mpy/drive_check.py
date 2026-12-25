"""Chassis task 1: check one drive motor, its #3297 driver board and its encoder together.

Pins are the robot's own (PCB-10 rev B): SLP 21; board L IN1/IN2 40/39, encoder L A/B 15/16;
board R IN1/IN2 42/41, encoder R A/B 6/7. Encoder supply from 3V3 (open-collector outputs;
machine.Encoder switches the pins to pull-up by itself).

  mpremote connect <port> cp mpy/drive_check.py :
  mpremote connect <port> exec "import drive_check; drive_check.hold('L')"   # meter first, supply off
  mpremote connect <port> exec "import drive_check; drive_check.run('L')"    # then spin, supply on

hold() keeps SLP, IN1 and IN2 high (that is 'brake', so nothing turns) to be metered at the board.
run() drives forward, brakes, drives backward, brakes, and prints the counts of each part.
"""
from machine import Pin, PWM, Encoder
import time

SLP = 21
DRIVE = {'L': (40, 39), 'R': (42, 41)}
ENC = {'L': (15, 16), 'R': (6, 7)}
FULL = 65535


def hold(side='L', secs=120):
    pins = [Pin(p, Pin.OUT, value=1) for p in (SLP,) + DRIVE[side]]
    print('board', side, 'signals high for', secs, 's: expect about 3 V from GND to SLP, AIN1, AIN2, BIN1, BIN2')
    try:
        time.sleep(secs)
    finally:
        for p in pins:
            p.value(0)
        print('signals off')


def run(side='L', power=0.5, secs=4.0, rounds=2):
    slp = Pin(SLP, Pin.OUT, value=0)
    a = PWM(Pin(DRIVE[side][0]), freq=20000, duty_u16=0)
    b = PWM(Pin(DRIVE[side][1]), freq=20000, duty_u16=0)
    ea, eb = ENC[side]
    enc = Encoder(0, Pin(ea), Pin(eb), phases=4, filter_ns=5000)
    low = int((1 - power) * FULL)
    result = {}

    def brake():
        a.duty_u16(FULL)
        b.duty_u16(FULL)
        time.sleep_ms(600)

    def count(ms):
        """Counts over ms, read often enough that a 16-bit wrap can't hide."""
        total, last = 0, enc.value()
        t0 = time.ticks_ms()
        while time.ticks_diff(time.ticks_ms(), t0) < ms:
            time.sleep_ms(50)
            v = enc.value()
            d = v - last
            last = v
            total += d - 65536 if d > 32768 else d + 65536 if d < -32768 else d
        return total

    try:
        brake()
        slp.value(1)
        time.sleep_ms(2)
        for n in range(rounds):
            for name, da, db in (('forward', FULL, low), ('backward', low, FULL)):
                a.duty_u16(da)
                b.duty_u16(db)
                c = count(int(secs * 1000))
                brake()
                result.setdefault(name, []).append(c)
                print('board', side, name, c, 'counts,', round(c / secs), 'per second')
    finally:
        a.duty_u16(0)
        b.duty_u16(0)
        slp.value(0)
        a.deinit()
        b.deinit()
        enc.deinit()
        print('stopped, board asleep')
    f, r = sum(result.get('forward', [0])), sum(result.get('backward', [0]))
    if f * r < 0 and min(abs(f), abs(r)) > 500:
        print('ENCODER OK: counts change sign with direction')
    elif abs(f) + abs(r) < 50:
        print('NO COUNTS: check green on 3V3, yellow on G, and the plug in the motor')
    else:
        print('NOT CLEAN: one of the two signal wires is probably loose')


if __name__ == '__main__':
    run('L')
