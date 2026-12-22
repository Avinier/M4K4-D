"""Bench Lesson 7: spin one drive motor through its Adafruit #3297 driver board.

Pins are the robot's own (PCB-10 rev B): SLP on GPIO21, board L IN1/IN2 on GPIO40/39,
board R IN1/IN2 on GPIO42/41. On the bench SLP comes straight from GPIO21 (3.3 V is
above the DRV8833's 2.5 V VIH); on the robot it goes through the PCB-10 AND gate.

Each board has AIN1+BIN1 and AIN2+BIN2 joined, so IN1/IN2 drive both bridges.
Slow decay as in power-boards.md 2.4: forward IN1 = 1, IN2 = PWM; reverse IN1 = PWM,
IN2 = 1; brake 1, 1. The PWM duty on the low input sets the drive fraction.

Run:  mpremote run driver_spin.py           (board L)
      edit SIDE = 'R' first for board R, or: mpremote exec "import driver_spin; driver_spin.spin('R')"
"""
from machine import Pin, PWM
import time

SIDE = 'L'
PINS = {'L': (40, 39), 'R': (42, 41)}
SLP = 21
FREQ = 20000
FULL = 65535


def spin(side=SIDE, power=0.5, secs=2.0):
    in1, in2 = PINS[side]
    slp = Pin(SLP, Pin.OUT, value=0)
    a = PWM(Pin(in1), freq=FREQ, duty_u16=0)
    b = PWM(Pin(in2), freq=FREQ, duty_u16=0)
    low = int((1 - power) * FULL)  # duty on the PWM input; it drives while that input is low

    def brake():
        a.duty_u16(FULL)
        b.duty_u16(FULL)

    try:
        slp.value(1)
        time.sleep_ms(2)  # wake takes up to 1 ms
        print('board', side, 'awake')
        for name, fwd in (('forward', True), ('backward', False)):
            if fwd:
                a.duty_u16(FULL)
                b.duty_u16(low)
            else:
                a.duty_u16(low)
                b.duty_u16(FULL)
            print(name + ', ' + str(int(power * 100)) + ' % power')
            time.sleep(secs)
            brake()
            print('brake')
            time.sleep_ms(500)
    finally:
        a.duty_u16(0)
        b.duty_u16(0)
        slp.value(0)
        a.deinit()
        b.deinit()
        print('stopped, board asleep')


if __name__ == '__main__':
    spin(SIDE)
