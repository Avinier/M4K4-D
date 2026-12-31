#!/usr/bin/env python3
"""Bench check for one Feetech bus servo (STS/ST magnetic-encoder series) on the FE-URT-1.

Plug in ONE servo at a time. Run from project/03-build/bench:

    .venv/bin/python feetech_check.py scan              # which ID and speed it answers on
    .venv/bin/python feetech_check.py info  --id 1      # read-only report, changes nothing
    .venv/bin/python feetech_check.py watch --id 1      # torque off: turn the horn by hand, watch the angle
    .venv/bin/python feetech_check.py move  --id 1      # small move at a 30 % torque limit, then torque off
    .venv/bin/python feetech_check.py talk  --id 1      # 1,000 position reads; counts any that fail
    .venv/bin/python feetech_check.py setid 2 --id 1    # change the ID (stored in the servo's EEPROM)

Make the venv once:  uv venv .venv && uv pip install --python .venv feetech-servo-sdk pyserial

Register addresses: archive/custom-pcbs/04-pcbs/feetech-link-contract.md and the Feetech
STS memory table. IDs for Makad: yaw 1, pitch 2, roll 3, at 1 Mbps (baud code 0).
"""
import argparse
import glob
import sys
import time

from scservo_sdk import COMM_SUCCESS, PacketHandler, PortHandler, SCS_TOHOST

# Feetech STS memory table (magnetic encoder versions)
FW_MAJOR, FW_MINOR, MODEL = 0, 1, 3
ID, BAUD = 5, 6
MIN_ANGLE, MAX_ANGLE = 9, 11
MAX_TEMP, MAX_VOLT, MIN_VOLT = 13, 14, 15
MAX_TORQUE = 16
PHASE = 18  # bit 5 set = no current feedback (STS3045M factory 0x6C)
MODE = 33
TORQUE_ENABLE, ACC, GOAL_POS = 40, 41, 42
TORQUE_LIMIT = 48
LOCK = 55
POS, SPEED, LOAD, VOLT, TEMP = 56, 58, 60, 62, 63
STATUS, MOVING, CURRENT = 65, 66, 69

BAUD_CODES = {0: 1000000, 1: 500000, 2: 250000, 3: 128000, 4: 115200, 6: 57600, 7: 38400}
STATUS_BITS = {1: "voltage", 2: "angle sensor", 4: "overheat", 8: "over-current", 32: "overload"}
MA_PER_COUNT = 6.5  # present current, per the link contract; confirm against the bench supply
COUNTS_PER_TURN = 4096


class Bus:
    def __init__(self, port_name, baud):
        self.port = PortHandler(port_name)
        if not self.port.openPort():
            sys.exit(f"Could not open {port_name}. Is another program using it?")
        self.set_baud(baud)
        self.pk = PacketHandler(0)  # STS/SMS use little-endian words

    def set_baud(self, baud):
        if not self.port.setBaudRate(baud):
            sys.exit(f"Could not set {baud} baud")
        self.baud = baud

    def _check(self, result, error, what):
        if result != COMM_SUCCESS:
            raise IOError(f"{what}: {self.pk.getTxRxResult(result)}")
        return error

    def ping(self, sid):
        model, result, _ = self.pk.ping(self.port, sid)
        return model if result == COMM_SUCCESS else None

    def r1(self, sid, addr):
        v, r, e = self.pk.read1ByteTxRx(self.port, sid, addr)
        self._check(r, e, f"read {addr}")
        return v

    def r2(self, sid, addr):
        v, r, e = self.pk.read2ByteTxRx(self.port, sid, addr)
        self._check(r, e, f"read {addr}")
        return v

    def w1(self, sid, addr, val):
        r, e = self.pk.write1ByteTxRx(self.port, sid, addr, val)
        self._check(r, e, f"write {addr}")

    def w2(self, sid, addr, val):
        r, e = self.pk.write2ByteTxRx(self.port, sid, addr, val)
        self._check(r, e, f"write {addr}")

    def goal(self, sid, pos, speed, acc):
        """Acceleration, goal position, goal time (0) and goal speed in one write from address 41."""
        data = [acc, pos & 0xFF, pos >> 8, 0, 0, speed & 0xFF, speed >> 8]
        r, e = self.pk.writeTxRx(self.port, sid, ACC, len(data), data)
        self._check(r, e, "write goal")


def find_port(given):
    if given:
        return given
    ports = sorted(set(glob.glob("/dev/cu.usbserial*") + glob.glob("/dev/cu.wchusbserial*")
                       + glob.glob("/dev/ttyUSB*")))
    if not ports:
        sys.exit("No USB serial port found. Is the adapter's mini-USB cable plugged in?\n"
                 "If it is, macOS may need the CH340 driver (wch.cn, CH341SER_MAC).")
    if len(ports) > 1:
        sys.exit("Several serial ports found; pick one with --port:\n  " + "\n  ".join(ports))
    return ports[0]


def deg(counts):
    return counts * 360.0 / COUNTS_PER_TURN


def status_text(bits):
    names = [n for b, n in STATUS_BITS.items() if bits & b]
    return ", ".join(names) if names else "none"


def scan_ids(bus, ids):
    found = []
    for sid in ids:
        model = bus.ping(sid)
        if model is not None:
            found.append((sid, model))
    return found


def cmd_scan(bus, args):
    bauds = list(BAUD_CODES.values()) if args.all_bauds else [bus.baud]
    any_found = False
    for baud in bauds:
        bus.set_baud(baud)
        print(f"Scanning IDs 0-252 at {baud} baud (about 10 s)...", flush=True)
        for sid, model in scan_ids(bus, range(253)):
            any_found = True
            print(f"  found ID {sid}, model number {model}, at {baud} baud")
    if not any_found:
        print("Nothing answered. Check: servo plugged into a 3-pin GVS port, supply ON at the\n"
              "V1/G terminal, adapter switch where the lesson says (5V, or 3.3V for the PCB-12 test).\n"
              "Then try --all-bauds.")


def cmd_info(bus, sid):
    if bus.ping(sid) is None:
        sys.exit(f"No answer from ID {sid} at {bus.baud} baud. Run 'scan' first.")
    pos = SCS_TOHOST(bus.r2(sid, POS), 15)
    load = SCS_TOHOST(bus.r2(sid, LOAD), 10)
    status = bus.r1(sid, STATUS)
    baud_code = bus.r1(sid, BAUD)
    rows = [
        ("model number", bus.r2(sid, MODEL)),
        ("firmware", f"{bus.r1(sid, FW_MAJOR)}.{bus.r1(sid, FW_MINOR)}"),
        ("ID / baud code", f"{bus.r1(sid, ID)} / {baud_code} ({BAUD_CODES.get(baud_code, '?')} baud)"),
        ("mode", f"{bus.r1(sid, MODE)} (0 = position mode)"),
        ("angle limits", f"{bus.r2(sid, MIN_ANGLE)} .. {bus.r2(sid, MAX_ANGLE)} counts"),
        ("max torque (stored)", f"{bus.r2(sid, MAX_TORQUE) / 10:.1f} %"),
        ("torque limit (now)", f"{bus.r2(sid, TORQUE_LIMIT) / 10:.1f} %"),
        ("max temperature", f"{bus.r1(sid, MAX_TEMP)} °C"),
        ("voltage window", f"{bus.r1(sid, MIN_VOLT) / 10:.1f} .. {bus.r1(sid, MAX_VOLT) / 10:.1f} V"),
        ("EEPROM lock", bus.r1(sid, LOCK)),
        ("torque on", bus.r1(sid, TORQUE_ENABLE)),
        ("position", f"{pos} counts ({deg(pos):.1f}°)"),
        ("load", f"{load / 10:.1f} %"),
        ("supply voltage", f"{bus.r1(sid, VOLT) / 10:.1f} V"),
        ("temperature", f"{bus.r1(sid, TEMP)} °C"),
        ("current", "not measured by this model (phase bit 5)" if bus.r1(sid, PHASE) & 32
         else f"{bus.r2(sid, CURRENT) * MA_PER_COUNT:.0f} mA"),
        ("error flags", f"0x{status:02X} ({status_text(status)})"),
    ]
    print(f"Servo ID {sid} at {bus.baud} baud")
    for name, val in rows:
        print(f"  {name:<20} {val}")


def cmd_talk(bus, sid, count):
    """Read the position `count` times and count replies that are missing or corrupted.
    Each read is a command the servo must decode and a reply the adapter must decode, so a
    clean run at the 3.3V switch setting shows the bus works both ways at 3.3 V (PCB-12 B5)."""
    if bus.ping(sid) is None:
        sys.exit(f"No answer from ID {sid} at {bus.baud} baud. Run 'scan' first.")
    bad = {}
    t0 = time.time()
    for i in range(count):
        _, result, _ = bus.pk.read2ByteTxRx(bus.port, sid, POS)
        if result != COMM_SUCCESS:
            why = bus.pk.getTxRxResult(result)
            bad[why] = bad.get(why, 0) + 1
        if (i + 1) % 250 == 0:
            print(f"  {i + 1} reads, {sum(bad.values())} failed", flush=True)
    failed = sum(bad.values())
    print(f"{count} reads of ID {sid} at {bus.baud} baud in {time.time() - t0:.1f} s: "
          f"{count - failed} good, {failed} failed")
    for why, n in bad.items():
        print(f"  {n} x {why}")
    print("PASS: every reply came back clean." if failed == 0 else
          "FAIL: some replies were lost or corrupted. Note the count and tell Claude.")


def cmd_watch(bus, sid, seconds):
    bus.w1(sid, TORQUE_ENABLE, 0)
    print(f"Torque off. Turn the horn by hand for {seconds} s; one line every 0.5 s.")
    end = time.time() + seconds
    last, crossed = None, False
    while time.time() < end:
        pos = SCS_TOHOST(bus.r2(sid, POS), 15)
        print(f"  {pos:5d} counts  {deg(pos):6.1f}°", flush=True)
        if last is not None and abs(pos - last) > COUNTS_PER_TURN // 2:
            crossed = True
        last = pos
        time.sleep(0.5)
    if crossed:
        # 2026-12-07 bench: after the shaft crossed 0/4095 while powered, the servo planned
        # moves the long way round until it was power-cycled.
        print("The shaft crossed the 0/4095 point. Switch the servo's power off and on before 'move'.")


def cmd_move(bus, sid, args):
    status = bus.r1(sid, STATUS)
    if status:
        sys.exit(f"Error flags set (0x{status:02X}: {status_text(status)}); not moving.")
    if bus.r1(sid, MODE) != 0:
        sys.exit("Servo is not in position mode (register 33 != 0); not moving.")
    lo, hi = bus.r2(sid, MIN_ANGLE), bus.r2(sid, MAX_ANGLE)
    if hi <= lo:  # 0/0 means no limits on some firmware
        lo, hi = 0, COUNTS_PER_TURN - 1
    start = SCS_TOHOST(bus.r2(sid, POS), 15)
    centre = min(max(start, lo + args.delta + 50), hi - args.delta - 50)
    print(f"Supply at the servo {bus.r1(sid, VOLT) / 10:.1f} V; start {start} counts; "
          f"torque limit {args.torque / 10:.0f} %; speed {args.speed} counts/s")

    bus.w2(sid, TORQUE_LIMIT, args.torque)
    # Torque on first: this servo resets its goal to the present position at torque-on,
    # so a goal written before it is discarded (2026-12-07 bench).
    bus.w1(sid, TORQUE_ENABLE, 1)
    peak_load = 0.0
    runaway = None
    try:
        for target in (centre, centre + args.delta, centre - args.delta, centre):
            bus.goal(sid, target, args.speed, args.acc)
            t0 = time.time()
            seg_peak = 0.0
            while time.time() - t0 < args.settle:
                seg_peak = max(seg_peak, abs(SCS_TOHOST(bus.r2(sid, LOAD), 10)) / 10)
                pos = SCS_TOHOST(bus.r2(sid, POS), 15)
                if abs(pos - centre) > args.delta + 150:   # ran off past every target
                    runaway = pos
                    break
                time.sleep(0.02)
            if runaway is not None:
                break
            pos = SCS_TOHOST(bus.r2(sid, POS), 15)
            peak_load = max(peak_load, seg_peak)
            print(f"  goal {target:5d}  reached {pos:5d}  error {pos - target:+4d} counts "
                  f"({deg(pos - target):+.2f}°)  peak drive {seg_peak:.1f} %")
    finally:
        bus.w1(sid, TORQUE_ENABLE, 0)
    if runaway is not None:
        sys.exit(f"STOPPED: the shaft ran off to {runaway} counts (centre {centre}). Torque is off. "
                 "Switch the servo's power off and on, then try again.")
    status = bus.r1(sid, STATUS)
    print(f"Torque off. Peak drive {peak_load:.1f} % (watch the bench supply for current); "
          f"temperature {bus.r1(sid, TEMP)} °C; error flags 0x{status:02X} ({status_text(status)})")


def cmd_setid(bus, sid, new):
    if not 0 <= new <= 252:
        sys.exit("ID must be 0-252")
    print("Checking that only one servo is on the bus (about 10 s)...", flush=True)
    found = scan_ids(bus, range(253))
    if [f[0] for f in found] != [sid]:
        sys.exit(f"Expected exactly one servo at ID {sid}; found {found or 'none'}. "
                 "Unplug the others first.")
    bus.w1(sid, LOCK, 0)                                   # unlock EEPROM
    bus.pk.write1ByteTxOnly(bus.port, sid, ID, new)        # it replies from the new ID, so don't wait
    time.sleep(0.1)
    if bus.ping(new) is None:
        sys.exit(f"No answer at the new ID {new}. Run 'scan'.")
    bus.w1(new, LOCK, 1)                                   # lock EEPROM again
    print(f"ID changed {sid} -> {new} and EEPROM locked. Power-cycle the servo, then run "
          f"'info --id {new}' to confirm it kept the new ID.")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=["scan", "info", "watch", "move", "talk", "setid"])
    ap.add_argument("new_id", nargs="?", type=int, help="for setid: the new ID")
    ap.add_argument("--id", type=int, default=1, help="servo ID to talk to (factory default 1)")
    ap.add_argument("--port", help="serial port (found automatically if only one)")
    ap.add_argument("--baud", type=int, default=1000000)
    ap.add_argument("--all-bauds", action="store_true", help="scan: try every baud rate")
    ap.add_argument("--seconds", type=float, default=15, help="watch: how long")
    ap.add_argument("--delta", type=int, default=200, help="move: counts each side (200 = 17.6°)")
    ap.add_argument("--speed", type=int, default=400, help="move: counts/s (never 0: 0 means full speed)")
    ap.add_argument("--acc", type=int, default=20, help="move: acceleration (0 means unlimited)")
    ap.add_argument("--torque", type=int, default=300, help="move: torque limit, 0-1000 (300 = 30 %%)")
    ap.add_argument("--settle", type=float, default=1.5, help="move: seconds per step")
    ap.add_argument("--count", type=int, default=1000, help="talk: how many reads")
    args = ap.parse_args()
    if args.speed <= 0 or args.acc <= 0:
        sys.exit("speed and acc must be above 0 (0 means unlimited on these servos)")

    bus = Bus(find_port(args.port), args.baud)
    try:
        if args.command == "scan":
            cmd_scan(bus, args)
        elif args.command == "info":
            cmd_info(bus, args.id)
        elif args.command == "watch":
            cmd_watch(bus, args.id, args.seconds)
        elif args.command == "move":
            cmd_move(bus, args.id, args)
        elif args.command == "talk":
            cmd_talk(bus, args.id, args.count)
        elif args.command == "setid":
            if args.new_id is None:
                sys.exit("setid needs the new ID, e.g. 'setid 2 --id 1'")
            cmd_setid(bus, args.id, args.new_id)
    except IOError as exc:
        sys.exit(f"Bus error: {exc}")
    finally:
        bus.port.closePort()


if __name__ == "__main__":
    main()
