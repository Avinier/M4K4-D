# MicroPython, MPU-6050 breakout on the ESP32-S3 with the D-126 pins:
# SCL GPIO8, SDA GPIO9, 100 kHz, address 0x68 (AD0 low).
# Copy it to the board once, then call one function per run:
#   .venv/bin/mpremote connect <port> cp mpy/mpu6050.py :
#   .venv/bin/mpremote connect <port> exec "import mpu6050; mpu6050.info()"
#   .venv/bin/mpremote connect <port> exec "import mpu6050; mpu6050.snapshot()"
#   .venv/bin/mpremote connect <port> exec "import mpu6050; mpu6050.stream(10)"
# The ESP32's I2C driver turns on its own weak pull-ups, so measure the
# breakout's pull-ups with a meter before SDA/SCL are connected.
import struct, time
from machine import I2C, Pin

WHO = {0x68: "MPU-6050 (genuine ID)", 0x70: "MPU-6500 (clone or relabel)",
       0x71: "MPU-9250", 0x73: "MPU-9255", 0x98: "unknown clone (0x98)",
       0x72: "unknown clone (0x72)"}


def bus():
    return I2C(0, scl=Pin(8), sda=Pin(9), freq=100_000)


def _addr(i2c):
    found = i2c.scan()
    print("I2C scan:", [hex(a) for a in found] or "nothing")
    for a in (0x68, 0x69):
        if a in found:
            return a
    print("No MPU at 0x68 or 0x69: check VCC, GND, SCL on 8, SDA on 9.")
    return None


def _wake(i2c, a):
    i2c.writeto_mem(a, 0x6B, b"\x00")  # PWR_MGMT_1: wake, internal clock
    i2c.writeto_mem(a, 0x1B, b"\x00")  # gyro +/-250 deg/s, 131 counts per deg/s
    i2c.writeto_mem(a, 0x1C, b"\x00")  # accel +/-2 g, 16384 counts per g
    time.sleep_ms(100)


def _read(i2c, a, who):
    ax, ay, az, t, gx, gy, gz = struct.unpack(">hhhhhhh", i2c.readfrom_mem(a, 0x3B, 14))
    temp = t / 340 + 36.53 if who == 0x68 else t / 333.87 + 21
    return (ax / 16384, ay / 16384, az / 16384, gx / 131, gy / 131, gz / 131, temp)


def info():
    i2c = bus()
    a = _addr(i2c)
    if a is None:
        return
    who = i2c.readfrom_mem(a, 0x75, 1)[0]
    print("address", hex(a), "| WHO_AM_I", hex(who), "=", WHO.get(who, "not a known InvenSense ID"))
    _wake(i2c, a)
    print("awake:", "yes" if i2c.readfrom_mem(a, 0x6B, 1)[0] & 0x40 == 0 else "no")


def snapshot(seconds=2):
    """Average over a few seconds while the board is held still."""
    i2c = bus()
    a = _addr(i2c)
    if a is None:
        return
    who = i2c.readfrom_mem(a, 0x75, 1)[0]
    _wake(i2c, a)
    n, s = 0, [0.0] * 7
    t0 = time.ticks_ms()
    while time.ticks_diff(time.ticks_ms(), t0) < seconds * 1000:
        for i, v in enumerate(_read(i2c, a, who)):
            s[i] += v
        n += 1
        time.sleep_ms(20)
    m = [v / n for v in s]
    g = (m[0] ** 2 + m[1] ** 2 + m[2] ** 2) ** 0.5
    print("%d samples | accel g X %+.3f Y %+.3f Z %+.3f (total %.3f) | gyro deg/s X %+.2f Y %+.2f Z %+.2f | %.1f C"
          % (n, m[0], m[1], m[2], g, m[3], m[4], m[5], m[6]))


def stream(seconds=10, every_ms=500):
    """Print live readings, for turning the board by hand."""
    i2c = bus()
    a = _addr(i2c)
    if a is None:
        return
    who = i2c.readfrom_mem(a, 0x75, 1)[0]
    _wake(i2c, a)
    t0 = time.ticks_ms()
    while time.ticks_diff(time.ticks_ms(), t0) < seconds * 1000:
        r = _read(i2c, a, who)
        print("accel g X %+.2f Y %+.2f Z %+.2f | gyro deg/s X %+7.1f Y %+7.1f Z %+7.1f" % r[:6])
        time.sleep_ms(every_ms)
